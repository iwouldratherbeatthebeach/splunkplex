"""Shared helpers for the SplunkPlex scripted inputs.

All diagnostic output is written to STDERR so that Splunk records it in
splunkd.log instead of indexing it as event data. Only the JSON event lines
printed by the individual input scripts go to STDOUT (and therefore the index).
"""

import json
import sys

import requests

import tautulli_config


def log(message):
    """Write a diagnostic line to stderr (captured by splunkd.log)."""
    sys.stderr.write("SplunkPlex: {}\n".format(message))


def call(cmd, **extra_params):
    """Call the Tautulli API and return the `response.data` payload.

    Returns the parsed `data` element on success, or None on any error.
    Never raises: errors are logged to stderr so a single bad poll does not
    crash the scripted input.
    """
    params = {
        "apikey": tautulli_config.TAUTULLI_API_KEY,
        "cmd": cmd,
    }
    params.update(extra_params)

    try:
        response = requests.get(
            tautulli_config.TAUTULLI_URL,
            params=params,
            timeout=getattr(tautulli_config, "TIMEOUT", 30),
            verify=getattr(tautulli_config, "VERIFY_SSL", True),
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as exc:
        log("request for '{}' failed: {}".format(cmd, exc))
        return None

    try:
        payload = response.json()
    except ValueError as exc:
        log("could not parse JSON for '{}': {}".format(cmd, exc))
        return None

    resp = payload.get("response", {})
    if resp.get("result") != "success":
        log("API error for '{}': {}".format(cmd, resp.get("message")))
        return None

    return resp.get("data")


def emit(record):
    """Print a single event as one line of JSON to stdout."""
    sys.stdout.write(json.dumps(record, separators=(",", ":")) + "\n")
