# SMM: stories of the day

`stories.json` lists the Instagram story for each day (Europe/Lisbon).
Images are 1080×1920 PNG in `stories/`, paths are relative to this folder.

Fields: `date`, `time`, `app`, `title`, `image` (may be null: share that day's Reels to story instead),
`link` (sticker URL with UTM), `sticker` (sticker text), `highlight`, `highlight_cover` (null unless the highlight is new), `note` (Russian, optional).

Raw URL for the bot:
https://raw.githubusercontent.com/AzenhaAI/madeira-ativa/smm-stories/smm/stories.json
