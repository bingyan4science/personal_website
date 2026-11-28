"""Behavior checks for publication notifications. All HTTP is mocked."""

import base64
from contextlib import ExitStack, redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError

import indexnow


SITE = 'https://bingyan.me'
HOME = SITE + '/'
ZH = SITE + '/zh/'
GUIDE = SITE + '/research/flow-matching-reasoning/'
REVISION = 'a' * 40
KEY = 'b' * 32
CONFIG = {
    'site': SITE,
    'repository': 'bingyan4science/personal_website',
    'state_branch': 'indexnow-state',
    'key_file': KEY + '.txt',
    'initial_urls': [ZH],
}


def xml_sitemap(*urls, revision=None):
    entries = ''.join(f'<url><loc>{url}</loc></url>' for url in urls)
    marker = f'<!-- indexnow-build:{revision} -->' if revision else ''
    return (marker + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            + entries + '</urlset>').encode()


def html_page(url, extra=''):
    return f'<html><head><link rel="canonical" href="{url}">{extra}</head></html>'.encode()


def response(url, body, mime='text/html', headers=None):
    return 200, body, url, {'Content-Type': mime, **(headers or {})}


class UrlSelectionTests(unittest.TestCase):
    def test_only_new_and_changed_urls_are_selected(self):
        previous = {HOME: 'old', ZH: 'same', GUIDE: 'removed'}
        current = {HOME: 'new', ZH: 'same', SITE + '/new/': 'added'}
        self.assertEqual(indexnow.changed_urls(previous, current), [HOME, SITE + '/new/'])

    def test_unchanged_and_removed_urls_do_not_trigger_submission(self):
        self.assertEqual(indexnow.changed_urls({HOME: 'same', ZH: 'removed'}, {HOME: 'same'}), [])

    def test_same_origin_and_clean_url_required(self):
        for url in ['http://bingyan.me/', 'https://other.example/',
                    'https://bingyan.me.evil.example/', 'https://bingyan.me:443/',
                    HOME + '?token=example', HOME + '#section',
                    'https://user:password@bingyan.me/']:
            with self.subTest(url=url), self.assertRaises(ValueError):
                indexnow.validate_url(url, SITE)
        self.assertEqual(indexnow.validate_url(ZH, SITE), ZH)

    def test_sitemap_deduplicates_and_rejects_empty_or_foreign_urls(self):
        self.assertEqual(indexnow.sitemap_urls(xml_sitemap(ZH, HOME, ZH), SITE), [HOME, ZH])
        for body in [xml_sitemap(), xml_sitemap('https://example.com/')]:
            with self.subTest(body=body), self.assertRaises(ValueError):
                indexnow.sitemap_urls(body, SITE)


class SnapshotTests(unittest.TestCase):
    def test_generated_revision_marker_does_not_make_unchanged_page_look_changed(self):
        original = b'<head>\n<title>Research guide</title>\n</head>\n'
        def marked(revision, title='Research guide'):
            return ('<head>\n  <meta name="indexnow-build" content="' + revision + '">\n'
                    '<title>' + title + '</title>\n</head>\n').encode()
        expected_hash = indexnow.content_hash(original, html=True)
        self.assertEqual(indexnow.content_hash(marked(REVISION), html=True), expected_hash)
        self.assertEqual(indexnow.content_hash(marked('c' * 40), html=True), expected_hash)
        self.assertNotEqual(indexnow.content_hash(marked(REVISION, 'Updated guide'), html=True), expected_hash)
        self.assertNotEqual(indexnow.content_hash(marked(REVISION)), expected_hash)

    def test_stale_html_is_retried_until_the_expected_revision_is_live(self):
        old_body = html_page(HOME, '<meta name="indexnow-build" content="' + 'c' * 40 + '">')
        fresh_body = html_page(HOME, '<meta name="indexnow-build" content="' + REVISION + '">')
        pages = [response(SITE + '/sitemap.xml', xml_sitemap(HOME, revision=REVISION), 'application/xml'),
                 response(HOME, old_body), response(HOME, fresh_body)]
        with patch.object(indexnow, 'request', side_effect=pages), patch.object(indexnow.time, 'sleep') as sleep:
            self.assertEqual(indexnow.snapshot(CONFIG, REVISION), {
                HOME: indexnow.content_hash(fresh_body, html=True)})
            sleep.assert_called_once_with(10)

    def test_stale_html_cannot_be_recorded_as_current(self):
        page = response(HOME, html_page(HOME))
        pages = [response(SITE + '/sitemap.xml', xml_sitemap(HOME, revision=REVISION), 'application/xml')] + [page] * 6
        with patch.object(indexnow, 'request', side_effect=pages), patch.object(indexnow.time, 'sleep'):
            with self.assertRaisesRegex(RuntimeError, 'Expected published content is not live'):
                indexnow.snapshot(CONFIG, REVISION)

    def test_stale_pdf_is_retried_against_the_checked_out_file(self):
        url = SITE + '/spark.pdf'
        body = b'%PDF-updated-public-draft'
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            (root / 'spark.pdf').write_bytes(body)
            pages = [response(SITE + '/sitemap.xml', xml_sitemap(url, revision=REVISION), 'application/xml'),
                     response(url, b'%PDF-old-draft', 'application/pdf'),
                     response(url, body, 'application/pdf')]
            with patch.object(indexnow, 'ROOT', root), patch.object(indexnow, 'request', side_effect=pages), \
                    patch.object(indexnow.time, 'sleep') as sleep:
                self.assertEqual(indexnow.snapshot(CONFIG, REVISION), {url: hashlib.sha256(body).hexdigest()})
                sleep.assert_called_once_with(10)

    def test_superseded_sitemap_never_leads_to_page_requests(self):
        old = response(SITE + '/sitemap.xml', xml_sitemap(HOME, revision='c' * 40), 'application/xml')
        with patch.object(indexnow, 'request', return_value=old) as request, \
                patch.object(indexnow.time, 'sleep'):
            with self.assertRaisesRegex(RuntimeError, 'Expected published sitemap is not live'):
                indexnow.snapshot(CONFIG, REVISION)
            self.assertEqual(request.call_count, 6)
            self.assertTrue(all(call.args == (SITE + '/sitemap.xml',) for call in request.call_args_list))

    def test_superseded_pdf_cannot_be_recorded_as_current(self):
        url = SITE + '/spark.pdf'
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            (root / 'spark.pdf').write_bytes(b'%PDF-current-draft')
            pages = [response(SITE + '/sitemap.xml', xml_sitemap(url, revision=REVISION), 'application/xml')]
            pages += [response(url, b'%PDF-old-draft', 'application/pdf')] * 6
            with patch.object(indexnow, 'ROOT', root), patch.object(indexnow, 'request', side_effect=pages), \
                    patch.object(indexnow.time, 'sleep'):
                with self.assertRaisesRegex(RuntimeError, 'Expected published content is not live'):
                    indexnow.snapshot(CONFIG, REVISION)

    def test_hashes_public_html_and_pdf_but_excludes_noindex(self):
        pdf_url = SITE + '/spark.pdf'
        hidden = SITE + '/hidden/'
        header_hidden = SITE + '/header-hidden.pdf'
        home_body = html_page(HOME)
        pdf_body = b'%PDF-public-manuscript-draft'
        pages = {
            SITE + '/sitemap.xml': response(SITE + '/sitemap.xml',
                xml_sitemap(HOME, pdf_url, hidden, header_hidden), 'application/xml'),
            HOME: response(HOME, home_body),
            pdf_url: response(pdf_url, pdf_body, 'application/pdf'),
            hidden: response(hidden, html_page(hidden, '<meta name="robots" content="noindex,follow">')),
            header_hidden: response(header_hidden, b'private', 'application/pdf', {'X-Robots-Tag': 'noindex'}),
        }
        with patch.object(indexnow, 'request', side_effect=lambda url: pages[url]):
            self.assertEqual(indexnow.snapshot(CONFIG), {
                HOME: hashlib.sha256(home_body).hexdigest(),
                pdf_url: hashlib.sha256(pdf_body).hexdigest(),
            })

    def test_bingbot_none_is_excluded(self):
        pages = [response(SITE + '/sitemap.xml', xml_sitemap(HOME), 'application/xml'),
                 response(HOME, html_page(HOME, '<meta name="bingbot" content="NONE">'))]
        with patch.object(indexnow, 'request', side_effect=pages):
            self.assertEqual(indexnow.snapshot(CONFIG), {})

    def test_redirect_or_wrong_canonical_aborts_snapshot(self):
        for page in [response(ZH, html_page(ZH)), response(HOME, html_page(ZH))]:
            with self.subTest(page=page), patch.object(indexnow, 'request', side_effect=[
                    response(SITE + '/sitemap.xml', xml_sitemap(HOME), 'application/xml'), page]):
                with self.assertRaises(ValueError):
                    indexnow.snapshot(CONFIG)


class SubmissionTests(unittest.TestCase):
    def test_accepted_statuses_and_correct_payload(self):
        for status in (200, 202):
            with self.subTest(status=status), patch.object(indexnow, 'request',
                    return_value=(status, b'', indexnow.ENDPOINT, {})) as request:
                self.assertEqual(indexnow.submit(CONFIG, KEY, [ZH]), status)
                request.assert_called_once_with(indexnow.ENDPOINT, {
                    'host': 'bingyan.me', 'key': KEY,
                    'keyLocation': SITE + '/' + KEY + '.txt', 'urlList': [ZH]})

    def test_empty_batch_never_calls_endpoint(self):
        with patch.object(indexnow, 'request') as request:
            self.assertIsNone(indexnow.submit(CONFIG, KEY, []))
            request.assert_not_called()

    def test_foreign_and_oversized_batches_never_call_endpoint(self):
        for urls in [['https://elsewhere.example/'], [ZH] * 10001]:
            with self.subTest(size=len(urls)), patch.object(indexnow, 'request') as request:
                with self.assertRaises(ValueError):
                    indexnow.submit(CONFIG, KEY, urls)
                request.assert_not_called()


class NotificationTests(unittest.TestCase):
    def setup_run(self, stack, prior, current, status=200, live_revision=REVISION, baseline=None):
        ledger = Mock()
        ledger.read.return_value = prior
        stack.enter_context(patch.object(indexnow, 'wait_for_publication', return_value=KEY))
        stack.enter_context(patch.object(indexnow, 'snapshot', return_value=current))
        stack.enter_context(patch.object(indexnow, 'deployed_revision', return_value=live_revision))
        stack.enter_context(patch.dict(indexnow.os.environ, {}, clear=True))
        stack.enter_context(redirect_stdout(io.StringIO()))
        if baseline is not None:
            baseline_file = stack.enter_context(patch.object(indexnow, 'BASELINE'))
            baseline_file.read_text.return_value = json.dumps({'hashes': baseline})
        request = stack.enter_context(patch.object(indexnow, 'request',
            return_value=(status, b'', indexnow.ENDPOINT, {})))
        return ledger, request

    def test_success_records_both_200_and_202_receipts(self):
        for status in (200, 202):
            with self.subTest(status=status), ExitStack() as stack:
                ledger, request = self.setup_run(stack, {'hashes': {HOME: 'old'}}, {HOME: 'new'}, status)
                self.assertEqual(indexnow.notify(CONFIG, REVISION, ledger), [HOME])
                request.assert_called_once()
                saved = ledger.save.call_args.args[0]
                self.assertEqual(saved['hashes'], {HOME: 'new'})
                self.assertEqual(saved['response_status'], status)
                self.assertEqual(saved['revision'], REVISION)
                self.assertEqual(saved['submitted_urls'], [HOME])

    def test_failed_submission_preserves_ledger_for_retry(self):
        with ExitStack() as stack:
            ledger, request = self.setup_run(stack, {'hashes': {HOME: 'old'}}, {HOME: 'new'})
            error = HTTPError(indexnow.ENDPOINT, 429, 'rate limited', {}, io.BytesIO())
            self.addCleanup(error.close)
            request.side_effect = error
            with self.assertRaises(HTTPError):
                indexnow.notify(CONFIG, REVISION, ledger)
            ledger.save.assert_not_called()

    def test_unexpected_response_does_not_advance_ledger(self):
        with ExitStack() as stack:
            ledger, _ = self.setup_run(stack, {'hashes': {HOME: 'old'}}, {HOME: 'new'}, 204)
            with self.assertRaises(RuntimeError):
                indexnow.notify(CONFIG, REVISION, ledger)
            ledger.save.assert_not_called()

    def test_revision_race_does_not_submit_or_advance(self):
        with ExitStack() as stack:
            ledger, request = self.setup_run(stack, {'hashes': {HOME: 'old'}},
                                            {HOME: 'new'}, live_revision='c' * 40)
            with self.assertRaisesRegex(RuntimeError, 'Publication changed'):
                indexnow.notify(CONFIG, REVISION, ledger)
            request.assert_not_called()
            ledger.save.assert_not_called()

    def test_first_run_uses_baseline_and_only_announces_chinese_homepage(self):
        current = {HOME: 'same-home', ZH: 'same-zh', GUIDE: 'same-guide'}
        with ExitStack() as stack:
            ledger, request = self.setup_run(stack, None, current, baseline=current)
            self.assertEqual(indexnow.notify(CONFIG, REVISION, ledger), [ZH])
            self.assertEqual(request.call_args.args[1]['urlList'], [ZH])
            self.assertEqual(ledger.save.call_args.args[0]['hashes'], current)

    def test_later_unchanged_run_does_not_repeat_bootstrap(self):
        current = {HOME: 'same-home', ZH: 'same-zh'}
        with ExitStack() as stack:
            ledger, request = self.setup_run(stack, {'hashes': current}, current)
            self.assertEqual(indexnow.notify(CONFIG, REVISION, ledger), [])
            request.assert_not_called()
            self.assertEqual(ledger.save.call_args.args[0]['submitted_urls'], [])


class LedgerTests(unittest.TestCase):
    def test_publishing_branch_cannot_be_selected_for_state_writes(self):
        with self.assertRaises(ValueError):
            indexnow.Ledger({**CONFIG, 'state_branch': 'master'}, 'test-token')

    def test_missing_branch_bootstraps_but_auth_errors_are_not_hidden(self):
        for status in (404, 403):
            ledger = indexnow.Ledger(CONFIG, 'test-token')
            error = HTTPError('https://api.github.com', status, 'error', {}, io.BytesIO())
            self.addCleanup(error.close)
            with self.subTest(status=status), patch.object(ledger, 'call',
                    side_effect=error):
                if status == 404:
                    self.assertIsNone(ledger.read())
                else:
                    with self.assertRaises(HTTPError):
                        ledger.read()

    def test_reads_existing_state_at_exact_branch_revision(self):
        ledger = indexnow.Ledger(CONFIG, 'test-token')
        state = {'version': 1, 'hashes': {HOME: 'unchanged'}}
        with patch.object(ledger, 'call', side_effect=[{'object': {'sha': REVISION}},
                {'content': base64.b64encode(json.dumps(state).encode()).decode()}]) as call:
            self.assertEqual(ledger.read(), state)
            self.assertEqual(call.call_args.args[0], '/contents/state.json?ref=' + REVISION)
            self.assertEqual(ledger.head, REVISION)


if __name__ == '__main__':
    unittest.main()
