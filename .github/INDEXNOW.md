# IndexNow after publication

The IndexNow workflow runs after a successful GitHub Pages deployment on `master`.
It waits for the published revision and ownership file, reads the live sitemap,
and compares content hashes with the last successful check. Only new or changed
public URLs are submitted. Pages with `noindex` and URLs outside the sitemap are
excluded. Removal from the sitemap does not automatically request removal from
search results. The SPARK PDF is eligible because it is in the public sitemap.

Revision markers in the sitemap and HTML guard against stale CDN responses.
The generated HTML marker is ignored when comparing content. Static files must
match the bytes in the published source revision before they can be submitted.

The initial setup announces the Chinese homepage published on November 27, 2026.
The checked-in baseline prevents a backfill of old, unchanged papers and guides.

The separate `indexnow-state` branch stores the durable submission ledger. It
contains only `state.json` and does not publish the website. The workflow uses
GitHub's short-lived token to update this branch. No personal access token or
Bing account credential is needed. The IndexNow ownership file is intentionally
public, as required by the protocol.

Open **Actions → Notify IndexNow after publication** to see the checked revision,
submitted URLs, and response code. HTTP 200 means received. HTTP 202 means received
with ownership validation pending. Neither means the URLs are indexed.

If a notification fails, its old ledger remains intact so the next publication
will retry outstanding changes. **Run workflow** on `master` can also retry a
notification after the current commit has finished publishing. A rerun may repeat
an accepted notification if saving the ledger previously failed.

The workflow has no daily timer and does not repeatedly submit unchanged pages.
Daily indexing checks are handled by the existing visibility monitor.

Local verification:

```sh
python3 -m unittest discover -s .github/scripts -p 'test_*.py'
```

The `--baseline` script option reads live public pages without submitting them.
It is for deliberate bootstrap maintenance, not ordinary publication.
