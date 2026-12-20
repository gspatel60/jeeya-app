# Jeeya Organics: farm website + ERP install page

- `/` (index.html): public farm website, English and Gujarati, static and responsive.
- `/app/`: installable "Jeeya ERP" page. Opens the ERP directly. Not listed in search.
- Only the website photos can be changed, from ERP > Settings > Website photos.
- Settings you may change live at the top of the script in `index.html` (`CONFIG`): ERP link, photos link, Google Maps link.
- Default pictures are in `img/`. Replace any file with one of the same name to change a default.
- To change the app icon: replace `logo.svg`, run `python3 make-icons.py`, copy the PNGs into `app/` as well.
