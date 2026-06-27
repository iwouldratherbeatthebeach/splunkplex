#!/usr/bin/env python
"""Splunk scripted input: Plex watch history from Tautulli (get_history).

Emits one JSON event per history row. A checkpoint file records the highest
`row_id` already indexed so each poll only emits new rows (no duplicates).
"""

import os

import tautulli_api
import tautulli_config

# Checkpoint lives in <app>/state/ so it survives restarts but is not indexed.
_STATE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "state")
_CHECKPOINT = os.path.join(_STATE_DIR, "history_checkpoint")


def _read_checkpoint():
    try:
        with open(_CHECKPOINT) as fh:
            return int(fh.read().strip())
    except (IOError, OSError, ValueError):
        return 0


def _write_checkpoint(row_id):
    try:
        if not os.path.isdir(_STATE_DIR):
            os.makedirs(_STATE_DIR)
        with open(_CHECKPOINT, "w") as fh:
            fh.write(str(row_id))
    except (IOError, OSError) as exc:
        tautulli_api.log("could not write history checkpoint: {}".format(exc))


def main():
    length = getattr(tautulli_config, "HISTORY_LENGTH", 100)
    data = tautulli_api.call(
        "get_history",
        length=length,
        order_column="date",
        order_dir="desc",
    )
    if data is None:
        return

    rows = data.get("data", []) or []
    last_seen = _read_checkpoint()
    max_row_id = last_seen

    # Tautulli returns newest first; emit oldest-to-newest for tidy ordering.
    for row in reversed(rows):
        try:
            row_id = int(row.get("row_id", 0))
        except (TypeError, ValueError):
            row_id = 0

        if row_id <= last_seen:
            continue

        tautulli_api.emit(row)
        if row_id > max_row_id:
            max_row_id = row_id

    if max_row_id > last_seen:
        _write_checkpoint(max_row_id)


if __name__ == "__main__":
    main()
