# Video library (Видеотека) — data for admin.azenha.ai

This folder lists every video in this repository (branch `youtube-cultural-map-video`) with its description, calendar date, AI label and status. The owner wants this library inside the admin panel at admin.azenha.ai.

- **Live version:** https://claude.ai/artifact/8ijRQ6VWbHg4c6o8PUpMtf (private to the owner).
- **Size:** 176 entries covering 465 files, 4.1 GB.

## Files
| File | What |
|---|---|
| `catalog.json` | One array, one object per video (all language versions together). About 1.9 MB because thumbnails are embedded as data URIs. |
| `index.html` | The standalone page: tabs by section, search, filters «только с датой» and «скрыть снятые». Fetches `catalog.json` from the same folder. |
| `group.py` + `build.py` | Regenerate the data (see «Rebuild» below). |

## Fields in `catalog.json`
| Field | Meaning |
|---|---|
| `s` | Section: `long`, `shorts`, `micro`, `quiz`, `ready`, `intro`, `clips`, `weekly`. |
| `t` | Title in Russian. For quizzes, the question as it appears on screen. |
| `d` | Description in Russian (for quizzes: the answer). |
| `n` | Note from the publishing calendar. |
| `dates` | Calendar dates, e.g. `["Чт 3.12"]`. December is 2026; January to March are 2027. |
| `ai` | `"да"` if the upload needs the AI label. |
| `st` | Status: `withdrawn` means never publish (an AI-generated person is in frame; the owner's rule is no footage with people); `check` means check something before posting (trail status, fresh data). |
| `dur` | Length in seconds. |
| `fmt` | `9:16` or `16:9`. |
| `img` | Thumbnail as a JPEG data URI. |
| `links[]` | One per language. `lg` is EN/PT/DE/RU, or «Видео» for single-file videos. `dl` is the raw GitHub URL; `view` is the GitHub file page. |
| `file` | File name pattern, with `{lg}` standing for the language. |

## Playing the videos in the admin panel
- `raw.githubusercontent.com` serves the files as `application/octet-stream` with `nosniff`, so browsers download them instead of playing them inline.
- jsDelivr refuses this branch (package over 50 MB, files over 20 MB).
- **Suggested fix:** in the stores-admin Worker, add a route such as `/video/<path>` that fetches `https://raw.githubusercontent.com/AzenhaAI/madeira-ativa/youtube-cultural-map-video/<path>`, forwards the `Range` header, and returns the body with `Content-Type: video/mp4` and `Accept-Ranges: bytes`.
  - `<video src="/video/...">` then plays inline, including seeking.
  - The repository is public, so no token is needed.
  - Put the route behind the same sign-in as the rest of the panel.

## Rebuild
Needs python3, ffmpeg and ffprobe:

```
cd youtube/catalog
python3 group.py groups.json
python3 build.py
```

- Thumbnails are cached in `thumbs/`.
- **Descriptions:**
  - curated videos: the `D` dict in `build.py`;
  - quizzes: `../quizzes/README.md`;
  - chapter clips: `../clips/README.md`;
  - micro-shorts: `../ativa_pr23_levada_da_azenha/src/cuts.json`.
- **Dates and notes:** `../UPLOAD_GUIDE.md`.
