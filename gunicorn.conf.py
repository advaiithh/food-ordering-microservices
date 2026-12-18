# Gunicorn reads this file automatically when started from the project root.
# Free Render services sleep when idle and take up to about a minute to wake,
# so the gateway must be allowed to wait that long for a backend service.
timeout = 120
