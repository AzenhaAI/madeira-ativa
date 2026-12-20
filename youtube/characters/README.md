# Character shorts (9:16, 11.5 s, EN)

Launch week: 21–26.12.2026, one character a day at 12:30, as a separate post next to the day's planned video.

Talking-animal shorts, one mascot per app. The character bible, scripts, sketches, raw clips and the build script are in `../../marketing/characters/`.

| File | Character | App | Date |
|---|---|---|---|
| `tentilhao_crumbs_en_1080x1920.mp4` | Tentilhão, Madeiran chaffinch | Madeira Ativa | Вт 22.12, 12:30 |
| `teira_trails_status_en_1080x1920.mp4` | Teira, Madeiran wall lizard (lagartixa) | Madeira Ativa | Пн 21.12, 12:30 |
| `papagaio_comboio_en_1080x1920.mp4` | Parrot | PapaGaio | Ср 23.12, 12:30 |
| `alfacat_drawdown_en_1080x1920.mp4` | Black cat | AlfaCat | Чт 24.12, 12:30 |
| `chimp_close_enough_en_1080x1920.mp4` | Chimpanzee | BullDozer | Пт 25.12, 12:30 |
| `owl_birth_time_en_1080x1920.mp4` | Barn owl | Lunario Duo | Сб 26.12, 12:30 |

- **AI label: yes** on every upload. The animals, voices and scenes are generated (Gemini 3.1 Flash Image for the first frame, Veo 3.1 Lite for motion and voice). No people in frame.
- **Captions, brand chip, end card (name, QR code, store badges):** drawn by `marketing/characters/finish.py`, not by the video model.
- **Teira:** the clip states the trail counts of 20.12.2026 (27 open, 16 closed). Check the live status on the posting day; rebuild if the counts changed.
- **AlfaCat:** «Not investment advice» stays on screen for the whole clip. Repeat it in the caption.
- **QR codes** lead to each app's page on azenha.ai with `utm_source=video&utm_medium=qr`.

## Series «How the levadas were made» (`levadas_series/`)

Six episodes, 11.5 s each, narrated by Teira. One a day at 12:30 from 28.12.2026 to 2.1.2027.

| Date | File | Episode |
|---|---|---|
| Пн 28.12 | `levadas_1_forest_en_1080x1920.mp4` | 1419, the island was one laurel forest |
| Вт 29.12 | `levadas_2_water_en_1080x1920.mp4` | Rain in the north, farms in the south |
| Ср 30.12 | `levadas_3_terraces_en_1080x1920.mp4` | Terraces, every basket of soil on someone's back |
| Чт 31.12 | `levadas_4_baskets_en_1080x1920.mp4` | 1460s, builders hanging in baskets |
| Пт 1.1 | `levadas_5_scale_en_1080x1920.mp4` | Over 3,000 km through cliffs and tunnels |
| Сб 2.1 | `levadas_6_today_en_1080x1920.mp4` | The levadeiro's path is today's trail |

- **AI label: yes.** The lizard and the people (episodes 3, 4, 6; seen from behind or far away, fictional) are generated.
- **Facts:** the Madeira Ativa history page (`/ativa/madeira_history`).
- **Captions** use the exact script text; the series plaque and end card are drawn by `marketing/characters/finish.py` (`EP` and `SCRIPT` variables).
