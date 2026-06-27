# SplunkPlex

A Splunk app for collecting and visualizing Plex data via [Tautulli](https://tautulli.com/).

The app ships three scripted inputs that poll the Tautulli API and index the
results as JSON, so every field Tautulli returns is automatically available in
Splunk:

| Input                    | Tautulli command | Sourcetype           | Default interval |
|--------------------------|------------------|----------------------|------------------|
| `tautulli_sessions.py`   | `get_activity`   | `tautulli:sessions`  | 60 s             |
| `tautulli_history.py`    | `get_history`    | `tautulli:history`   | 300 s            |
| `tautulli_libraries.py`  | `get_libraries`  | `tautulli:libraries` | 3600 s           |

## Requirements

- A running Tautulli instance with the API enabled.
- The Python `requests` library available to Splunk's Python (bundled with
  current Splunk releases; install into the app's `bin` if missing).

## Setup

1. Copy this app to `$SPLUNK_HOME/etc/apps/splunkplex`.
2. Edit `bin/tautulli_config.py` and set:
   - `TAUTULLI_API_KEY` — from Tautulli > Settings > Web Interface > API.
   - `TAUTULLI_URL` — e.g. `http://192.168.1.10:8181/api/v2` (no trailing slash).
   - Optionally `VERIFY_SSL`, `TIMEOUT`, and `HISTORY_LENGTH`.
3. Ensure the target index exists. The inputs write to `index = media`.
   `local/indexes.conf` will create it on an indexer, or change the index name
   in `local/inputs.conf` to one you already have.
4. Restart Splunk (or reload the inputs).

## Verify

```
index=media sourcetype=tautulli:sessions
index=media sourcetype=tautulli:history
index=media sourcetype=tautulli:libraries
```

Fields such as `username`, `full_title`, `platform`, `quality_profile`,
`transcode_decision`, etc. are extracted automatically (`KV_MODE = json`).

## Notes

- Scripts print only JSON events to stdout; status and error messages go to
  stderr and appear in `splunkd.log`, so they are never indexed as junk events.
- `tautulli_history.py` keeps a checkpoint in `state/history_checkpoint` so each
  poll only indexes new rows (no duplicates).

Cheers!
