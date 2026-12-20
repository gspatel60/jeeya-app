# Jeeya ERP – install wrapper (GitHub Pages)

Makes your Apps Script ERP installable on Android and iPhone. No data or secrets are stored here.

## 1. Publish (free)
1. GitHub → New repository → name `jeeya-app` → Public → Create.
2. Upload all files from this folder (Add file → Upload files) → Commit.
3. Settings → Pages → Source: Deploy from a branch → `main` / root → Save.
4. After ~1 minute your link is `https://<your-username>.github.io/jeeya-app/`.

## 2. Your app link
Only one setting, at the top of the script in `index.html`:
`var APP_URL = '...'` (your Apps Script `/exec` URL). Change it if you redeploy as a new deployment.
(Using Deploy > Manage deployments > Edit > New version keeps the same URL.)

## 3. Install
- **Android (Chrome):** open the Pages link, sign in with your Gmail, ⋮ → Install app / Add to Home screen.
- **iPhone (Safari):** open the Pages link → Share → Add to Home Screen.
  Safari may block Google sign-in inside the wrapper. If the app does not load, use the "Open directly" link
  on the help bar, or add your `/exec` link itself to the Home Screen.

## 4. Change the logo
Replace `logo.svg` (square) or add a square `logo.png`, then run `python3 make-icons.py`
(needs `pip install pillow cairosvg`), and upload the new PNG files. Or just replace
`icon-192.png`, `icon-512.png`, `icon-maskable-512.png` (512 px) and `apple-touch-icon.png` (180 px) by hand.
Bump `V = 'jeeya-shell-v1'` in `sw.js` to `v2` so phones refresh the cache.

## Notes
- Offline: the shell opens and shows "No internet"; data needs a connection.
- The Apps Script deployment must allow your account ("Only myself" works when you are signed in to that Gmail).
