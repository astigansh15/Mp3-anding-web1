# gangstashorts producer (backup)
Engine, rules and history for the gangstashorts hip hop history Shorts (TikTok, Facebook Reels, YouTube Shorts).

- **MASTER_RULES.md** — every current rule (read this first)
- **RULES_ADDENDUM.md** — dated rule log
- **history.json** — used topics, hooks, hook styles, settings and music (never repeat these)
- **videos.json** — download-hub data for every finished video
- **engine/** — cairo vector renderer (`engine.py`, `render.py`, `scenes_*.py`), face/safe-zone audit, thumbnail overlay, audio mix, channel kit
- **build_final.sh** — concat slides, cover frame, narration/beat mix, embedded cover art
- **page_gen.py** — builds the private download hub page
- **projects/** — scripts and word timestamps of finished videos
- **setup.sh** — restores the workspace in a fresh session

Rendered videos, audio and art are not stored here (too large); they live on the private download hub.
