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

## Series «AlfaCat explains» (`alfacat_series/`)

Three episodes, 11.5 s each, with the black cat. One a day at 16:00, 21–23.12.2026.

| Date | File | Episode |
|---|---|---|
| Пн 21.12 | `alfacat_1_anthropic_market_cap_en_1080x1920.mp4` | Anthropic, $2 trillion: what market cap is |
| Вт 22.12 | `alfacat_2_nvidia_drawdown_en_1080x1920.mp4` | Nvidia 42% below its high: what a drawdown is |
| Ср 23.12 | `alfacat_3_anthropic_nvidia_chips_en_1080x1920.mp4` | Anthropic eyes $17 billion for Nvidia chips |

- **AI label: yes.** «Not investment advice» is on screen throughout, spoken by the cat, and must be in the caption.
- **Sources (shown on screen):** Nvidia figure from AlfaCat data as of 18 Dec 2026; the Anthropic figures are third-party news headlines in the AlfaCat feed (17–18 Dec 2026).
- **Anthropic is not in AlfaCat's instrument list yet** (checked 19.12 data). The QR code leads to the app, where the stock cannot be found.
- **Check before posting:** the Nvidia figure goes stale; compare with the app on the day.

## Series «Chimp vs the data» (`bulldozer_series/`)

Three episodes, 11.5 s each, with the chimpanzee. Dates per network: `ROTATION.md`.

| File | Episode | Figure (BullDozer data, checked 20.12.2026) |
|---|---|---|
| `bulldozer_1_portugal_peace_en_1080x1920.mp4` | Guess the country: seventh most peaceful | Global Peace Index 2025: Portugal 7th of 160 |
| `bulldozer_2_portugal_renewables_en_1080x1920.mp4` | 85% renewable electricity | Renewable electricity 2024: Portugal 85.2% |
| `bulldozer_3_finland_happiness_en_1080x1920.mp4` | Happiest country: Finland, again | World Happiness Report 2025: Finland 1st of 147 |

- **AI label: yes.** The source of each figure is shown on screen.

## Series «Portugal, not Brazil» (`papagaio_series/`)

Three episodes, 11.5 s each, with the parrot. Dates per network: `ROTATION.md`.

| File | Episode |
|---|---|
| `papagaio_1_autocarro_en_1080x1920.mp4` | Bus: autocarro, not ônibus (re-shot 20.12 without the waiting joke) |
| `papagaio_2_coffee_en_1080x1920.mp4` | Coffee: bica in Lisbon, cimbalino in Porto, chinesa in Madeira |
| `papagaio_3_estou_a_fazer_en_1080x1920.mp4` | «Estou a fazer», not «estou fazendo» |

- **AI label: yes.** Captions use the exact script; the generated voice's Portuguese pronunciation should be checked by ear before posting.

## Film «New Year in Madeira» with the nutcracker (`newyear/`)

| File | What |
|---|---|
| `newyear_in_madeira_full_en_1080x1920.mp4` | Full film, 47 s: five scenes, the events list card, end card with QR |
| `newyear_1_best_new_year_en_1080x1920.mp4` … `newyear_5_sea_dip_and_kings_en_1080x1920.mp4` | The same five scenes as separate 11.5 s reels |

| `newyear_in_madeira_full_music_en_1080x1920.mp4` | The full film with Tchaikovsky under the voice |
| `newyear_fireworks_music_en_1080x1920.mp4` | Fireworks scene with Tchaikovsky, 11.5 s, for 31.12 |
| `newyear_dance_music_en_1080x1920.mp4` | The nutcracker dances, no words, Tchaikovsky, 11.5 s |

- **Music credit (required in every caption with music):** "Dance of the Sugar Plum Fairies" Kevin MacLeod (incompetech.com), CC BY 4.0.
- **Facts** (Madeira Ativa events calendar, 20.12.2026): Noite do Mercado 23.12; São Silvestre 28.12, 18:00; fireworks 31.12, eight minutes, Funchal and Porto Santo; Madeira Plunge 1.1; Cantar os Reis 5.1; Aldeia de Natal until 6.1.
- **«The best New Year in the world»** is the nutcracker's opinion («They say…»), not a sourced claim.
- **AI label: yes.** The nutcracker, the streets, the crowds and the fireworks are generated; the street scenes do not show real Funchal streets.
- **Post before 23.12**, otherwise the first dates in the film are already past.
