#!/usr/bin/env python3
"""Notify IndexNow after GitHub Pages publishes, using a durable submission ledger."""

import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import time
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.error import HTTPError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / '.github/indexnow/config.json'
BASELINE = ROOT / '.github/indexnow/baseline.json'
ENDPOINT = 'https://api.indexnow.org/indexnow'


def request(url, payload=None, token=None):
    headers = {'User-Agent': 'bingyan.me-IndexNow/1.0', 'Cache-Control': 'no-cache'}
    if token:
        headers['Authorization'] = f'Bearer {token}'
        headers['Accept'] = 'application/vnd.github+json'
        headers['X-GitHub-Api-Version'] = '2022-11-28'
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers['Content-Type'] = 'application/json'
    with urlopen(Request(url, data=data, headers=headers), timeout=30) as response:
        return response.status, response.read(), response.geturl(), response.headers


def validate_url(url, site):
    parsed, origin = urlsplit(url), urlsplit(site)
    if (parsed.scheme, parsed.netloc) != (origin.scheme, origin.netloc):
        raise ValueError(f'URL outside configured site: {url}')
    if parsed.query or parsed.fragment or parsed.username or parsed.password:
        raise ValueError(f'URL is not a clean canonical URL: {url}')
    return url


def sitemap_urls(body, site):
    root = ET.fromstring(body)
    ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
    if root.tag != '{http://www.sitemaps.org/schemas/sitemap/0.9}urlset':
        raise ValueError('Expected a sitemap URL set')
    urls = sorted({validate_url(node.text.strip(), site)
                   for node in root.findall('s:url/s:loc', ns) if node.text})
    if not urls:
        raise ValueError('Refusing an empty sitemap')
    return urls


class PageMetadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.noindex = False
        self.canonical = None
        self.build_revision = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta' and attrs.get('name', '').lower() in ('robots', 'bingbot'):
            directives = re.split(r'[\s,]+', attrs.get('content', '').lower())
            self.noindex |= 'noindex' in directives or 'none' in directives
        if tag == 'link' and 'canonical' in attrs.get('rel', '').lower().split():
            self.canonical = attrs.get('href')
        if tag == 'meta' and attrs.get('name') == 'indexnow-build':
            self.build_revision = attrs.get('content')


def content_hash(body, html=False):
    if html:
        # This generated freshness marker changes on every build, not the page content.
        body = re.sub(rb'^[ \t]*<meta name="indexnow-build" content="[0-9a-f]*">\r?\n',
                      b'', body, flags=re.MULTILINE)
    return hashlib.sha256(body).hexdigest()


def snapshot(config, expected=None):
    site = config['site']
    for attempt in range(6):
        _, xml, final, _ = request(site + '/sitemap.xml')
        validate_url(final, site)
        if not expected or f'<!-- indexnow-build:{expected} -->'.encode() in xml:
            break
        if attempt == 5:
            raise RuntimeError('Expected published sitemap is not live')
        time.sleep(10)
    hashes = {}
    for url in sitemap_urls(xml, site):
        for attempt in range(6):
            _, body, final, headers = request(url)
            if final != url:
                raise ValueError(f'Sitemap URL redirects: {url} -> {final}')
            noindex = 'noindex' in headers.get('X-Robots-Tag', '').lower()
            html = 'text/html' in headers.get('Content-Type', '').lower()
            if html:
                meta = PageMetadata()
                meta.feed(body.decode('utf-8'))
                noindex |= meta.noindex
                fresh = not expected or meta.build_revision == expected
                if fresh and not noindex and meta.canonical != url:
                    raise ValueError(f'Unexpected canonical on {url}: {meta.canonical}')
            else:
                source = (ROOT / unquote(urlsplit(url).path).lstrip('/')).resolve()
                if not source.is_relative_to(ROOT):
                    raise ValueError('Static URL escapes the site source')
                fresh = not expected or (source.is_file() and source.read_bytes() == body)
            if fresh:
                if not noindex:
                    hashes[url] = content_hash(body, html)
                break
            if attempt == 5:
                raise RuntimeError(f'Expected published content is not live: {url}')
            time.sleep(10)
    return hashes


def changed_urls(previous, current):
    # Removal from the sitemap can be intentional exclusion, not deletion.
    return sorted(url for url, digest in current.items() if previous.get(url) != digest)


def deployed_revision(config):
    _, body, final, _ = request(config['site'] + '/indexnow-deployment.json')
    validate_url(final, config['site'])
    revision = json.loads(body)['revision']
    if not isinstance(revision, str) or not re.fullmatch(r'[0-9a-f]{40}', revision):
        raise ValueError('Published deployment marker has no valid revision')
    return revision


def wait_for_publication(config, expected):
    key = (ROOT / config['key_file']).read_text().strip()
    if not re.fullmatch(r'[0-9a-f]{32}', key) or config['key_file'] != key + '.txt':
        raise ValueError('Invalid IndexNow ownership file')
    for attempt in range(10):
        try:
            revision = deployed_revision(config)
            _, body, final, _ = request(config['site'] + '/' + config['key_file'])
            if revision == expected and final == config['site'] + '/' + config['key_file'] and body.decode().strip() == key:
                return key
        except (HTTPError, ValueError, KeyError):
            pass
        if attempt < 9:
            time.sleep(10)
    raise RuntimeError('Expected deployment and ownership file are not live. No URLs submitted.')


class Ledger:
    """Use one file on a dedicated branch, never the publishing branch."""
    def __init__(self, config, token):
        self.api = 'https://api.github.com/repos/' + config['repository']
        self.branch = config['state_branch']
        if self.branch != 'indexnow-state':
            raise ValueError('Only the indexnow-state branch may be written')
        self.token = token
        self.head = None

    def call(self, path, payload=None):
        _, body, _, _ = request(self.api + path, payload, self.token)
        return json.loads(body)

    def read(self):
        try:
            ref = self.call('/git/ref/heads/' + self.branch)
        except HTTPError as error:
            if error.code == 404:
                return None
            raise
        self.head = ref['object']['sha']
        content = self.call('/contents/state.json?ref=' + self.head)
        state = json.loads(base64.b64decode(content['content']))
        if state.get('version') != 1 or not isinstance(state.get('hashes'), dict):
            raise ValueError('Invalid saved submission ledger')
        return state

    def save(self, state):
        tree = self.call('/git/trees', {'tree': [{
            'path': 'state.json', 'mode': '100644', 'type': 'blob',
            'content': json.dumps(state, indent=2) + '\n'
        }]})
        commit = self.call('/git/commits', {
            'message': 'Record IndexNow publication ' + state['revision'][:12],
            'tree': tree['sha'], 'parents': [self.head] if self.head else []
        })
        if self.head:
            # Updating a ref requires PATCH rather than the POST helper.
            body = json.dumps({'sha': commit['sha'], 'force': False}).encode()
            req = Request(self.api + '/git/refs/heads/' + self.branch, data=body,
                          method='PATCH', headers={
                              'Authorization': f'Bearer {self.token}',
                              'Accept': 'application/vnd.github+json',
                              'Content-Type': 'application/json',
                              'User-Agent': 'bingyan.me-IndexNow/1.0'})
            with urlopen(req, timeout=30) as response:
                response.read()
        else:
            self.call('/git/refs', {'ref': 'refs/heads/' + self.branch, 'sha': commit['sha']})


def submit(config, key, urls):
    if not urls:
        return None
    if len(urls) > 10000:
        raise ValueError('Submission exceeds the IndexNow batch limit')
    for url in urls:
        validate_url(url, config['site'])
    payload = {'host': urlsplit(config['site']).netloc, 'key': key,
               'keyLocation': config['site'] + '/' + config['key_file'], 'urlList': urls}
    status, _, _, _ = request(ENDPOINT, payload)
    if status not in (200, 202):
        raise RuntimeError(f'IndexNow returned unexpected status {status}')
    return status


def notify(config, expected, ledger):
    key = wait_for_publication(config, expected)
    state = ledger.read()
    previous = state['hashes'] if state else json.loads(BASELINE.read_text())['hashes']
    current = snapshot(config, expected)
    urls = changed_urls(previous, current)
    if state is None:
        # Announce the Chinese homepage published during this setup, not old papers.
        urls = sorted(set(urls) | (set(config['initial_urls']) & current.keys()))
    if deployed_revision(config) != expected:
        raise RuntimeError('Publication changed during inspection. No URLs submitted.')
    status = submit(config, key, urls)
    # Never advance the ledger after a failed submission. A later publish retries it.
    ledger.save({'version': 1, 'revision': expected, 'hashes': current,
                 'checked_at': datetime.now(timezone.utc).isoformat(),
                 'submitted_urls': urls, 'response_status': status})
    lines = ['## IndexNow publication check', '',
             f'Published revision: `{expected}`',
             f'Public sitemap URLs checked: {len(current)}',
             f'New or changed URLs submitted: {len(urls)}']
    if status:
        lines.append(f'IndexNow response: HTTP {status}. Receipt does not confirm indexing.')
    lines.extend([''] + [f'- {url}' for url in urls])
    report = '\n'.join(lines) + '\n'
    print(report)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as summary:
            summary.write(report)
    return urls


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', action='store_true', help='Capture current public pages without submitting')
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    if args.baseline:
        hashes = snapshot(config)
        BASELINE.write_text(json.dumps({'hashes': hashes}, indent=2) + '\n')
        print(f'Captured {len(hashes)} public URLs as the initial baseline. Nothing submitted.')
        return
    if os.environ.get('GITHUB_REPOSITORY') != config['repository']:
        raise RuntimeError('Notifications run only in the configured GitHub repository')
    expected = os.environ['INDEXNOW_EXPECTED_REVISION']
    if not re.fullmatch(r'[0-9a-f]{40}', expected):
        raise ValueError('Invalid expected published revision')
    notify(config, expected, Ledger(config, os.environ['GITHUB_TOKEN']))


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'IndexNow notification failed: {error}', file=sys.stderr)
        sys.exit(1)
