#!/usr/bin/env python
"""Splunk scripted input: current Plex activity from Tautulli (get_activity).

Emits one JSON event per active stream to stdout. If there is no activity,
nothing is indexed (a note is written to splunkd.log instead).
"""

import time

import tautulli_api


def main():
    data = tautulli_api.call("get_activity")
    if data is None:
        return  # error already logged to stderr

    sessions = data.get("sessions", []) or []
    poll_time = int(time.time())

    if not sessions:
        tautulli_api.log("no active sessions")
        return

    for session in sessions:
        # Pass through every field Tautulli returns, then add context.
        record = dict(session)
        record["poll_time"] = poll_time
        record["stream_count"] = data.get("stream_count")
        record["total_bandwidth"] = data.get("total_bandwidth")
        tautulli_api.emit(record)


if __name__ == "__main__":
    main()
