#!/usr/bin/env python
"""Splunk scripted input: Plex library statistics from Tautulli (get_libraries).

Emits one JSON event per library section (item counts, type, etc.). Intended to
run on a long interval (e.g. hourly) to track library growth over time.
"""

import time

import tautulli_api


def main():
    data = tautulli_api.call("get_libraries")
    if data is None:
        return

    # get_libraries returns a list of library dicts.
    libraries = data if isinstance(data, list) else data.get("data", []) or []
    poll_time = int(time.time())

    if not libraries:
        tautulli_api.log("no libraries returned")
        return

    for library in libraries:
        record = dict(library)
        record["poll_time"] = poll_time
        tautulli_api.emit(record)


if __name__ == "__main__":
    main()
