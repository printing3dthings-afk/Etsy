# onbrandcraftz.com link page

`index.html` is the whole site: the page the business-card QR code opens.
It is a copy of `business/links/OnBrandCraftz_Links.html`, kept here so the
hosting service publishes only this folder and nothing else in the repo.

- Hosting: Cloudflare Pages, connected to this repo, root directory `site`,
  no build command. A push that changes `site/` republishes the page.
- `_redirects`: `/card` and `/links` show the same page. Print `/card` on the
  QR so card scans show up as their own path in Cloudflare Web Analytics.
- Items marked `data-hide-after` disappear on their own after that time
  (holiday order-by notes), so a printed card never points to stale dates.
- Edit `index.html` here, open a PR, and the page updates when it merges.

## Photos
`img/` holds small WebP copies of Scott's own print photos (tagged REAL in
`business/media_library`), with camera data stripped. They are ordinary files,
not Git LFS, so Cloudflare Pages can serve them. Use only real photos of our own
prints here; if a 3D render is ever added, label it on the page as a render.
