# tautulli_config.py
#
# Connection settings for the Tautulli API used by the SplunkPlex scripted inputs.
# Edit the two required values below, then (optionally) tune the others.

# --- Required ---------------------------------------------------------------

# Your Tautulli API key (Tautulli > Settings > Web Interface > API).
TAUTULLI_API_KEY = 'CHANGE_ME'

# Base URL of the Tautulli API endpoint, with NO trailing slash.
# Format: http(s)://<host>:<port>/api/v2
# Example: 'http://192.168.1.10:8181/api/v2'
TAUTULLI_URL = 'http://CHANGE_ME:8181/api/v2'

# --- Optional ---------------------------------------------------------------

# Verify TLS certificates. Set to False only if Tautulli uses a self-signed
# certificate over HTTPS. Leave True for plain HTTP or a valid certificate.
VERIFY_SSL = True

# Per-request timeout, in seconds.
TIMEOUT = 30

# Number of recent history rows to request each poll (get_history).
HISTORY_LENGTH = 100
