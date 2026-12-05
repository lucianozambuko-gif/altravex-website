# Altravex Corporation website

Static site for altravex.co.zw.

- `site/` is what goes live (copied into `public_html` on deploy).
- `src/build.py` generates the HTML pages: `python3 src/build.py site`. CSS is in `site/assets/css/site.css`.
- Deploy: cPanel > Git Version Control > altravex-website > Pull or Deploy > "Update from Remote", then "Deploy HEAD Commit".

Partner logos: drop the official files into `site/assets/img/partners/` named `opentext`, `ajax`, `hikvision` (.svg or .png), then rebuild. Until then a text wordmark is shown.
