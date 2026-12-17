# NFL baseline research — 2026-12-16
Source: nflverse schedules, maintained by Lee Sharpe (https://github.com/nflverse/nflverse-data/releases/tag/schedules). Upstream licensing overview: https://github.com/nflverse (CC BY 4.0 generally; verify dataset-specific terms before redistribution).
Download games.csv from the schedules release; run python3 research/nfl_import.py games.csv > games.json then node research/nfl_eval.mjs games.json.
No results yet. The 36-hour delay is a conservative proxy, not actual completion timestamps; historical revisions and team relocations require further handling. Fixed parameters, 2024–25 seasons held out, 50% reference. This is research only; no forecasts enabled.
