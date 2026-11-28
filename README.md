# cup_handle_ideas

Standalone chart drawers for isolated tickers. Thin CLI wrappers around the
detector/chart code in the `dashboard-screener` repo (`src/patterns/`), so the
pictures always match the screener.

- `cupAndHandle/draw_cup_handle.py` — Cup & Handle (`--preset strict|default|loose`)
- `cupAndHandle/draw_glb.py` — Green Line Breakout (`--scenario`, `--as-of`, `--follow`, `--history`)

PNGs are written to `cupAndHandle/charts/` (not tracked).
Expects dashboard-screener as a sibling of `sandBox/` (`_invest2024/python/dashboard-screener`); `DASH` is resolved relative to the script.
