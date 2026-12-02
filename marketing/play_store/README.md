# Google Play / App Store graphics

| Files | Size | What |
|---|---|---|
| `<app>_feature_graphic_<lang>_1024x500.png` | 1024×500 | Google Play feature graphic: Ativa (EN, PT, DE, RU), BullDozer (EN, PT), AlfaCat (EN, PT), PapaGaio (EN, PT, RU), Lunario Duo (EN, PT) |
| `<app>_screenshot_<1-4>_<lang>_1080x1920.png` | 1080×1920 | Phone screenshots with a caption. Ativa EN/PT/DE/RU (each language shows its own interface); BullDozer, AlfaCat EN/PT; PapaGaio EN/PT/RU |

- **Source of the screens:** the live web pages of each app (azenha.ai), captured 1.12.2026 at phone size. If the native app looks different, retake the screens from the app; the captions stay.
- **PapaGaio, BullDozer and AlfaCat:** the PT/RU screenshots show the English interface under a translated caption. Retake with the app switched to that language if you prefer.
- **AlfaCat:** every screenshot carries «Not investment advice».
- **Lunario Duo:** feature graphic only. Its screens come from the native app.
- **Where to upload:** Play Console → Grow → Store presence → Main store listing (and → Translations for each language).
- **Promo video:** paste the YouTube link of the app's tour.
- **Rebuild:** `node shots.js shots.json` captures the screens, `python3 compose.py` composes them.
