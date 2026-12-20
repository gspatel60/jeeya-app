# Jeeya Organics website + ERP install page

- `/` English site, `/gu/` Gujarati site (both generated), `/app/` installable ERP page (not in search).
- Everything on the site comes from `content.json`. You edit it in the ERP: Settings > Website builder > Publish.
- `build.py` turns `content.json` into the two pages, `sitemap.xml` and `robots.txt`. A GitHub Action (`.github/workflows/build.yml`) runs it automatically whenever `content.json` changes.
- Pictures you upload are copied by Publish into `img/u/`. Built-in pictures are in `img/`.
- Manual build: `python3 build.py`. App icon: replace `logo.svg`, run `python3 make-icons.py`, copy PNGs to `app/`.
- Custom domain: in the builder set Contact & search > Website address, publish, then add the domain in GitHub Settings > Pages.
