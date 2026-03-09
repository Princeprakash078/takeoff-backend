
import time

REQUEST_LOG = {}

LIMIT = 100
WINDOW = 60

def check_rate_limit(api_key):

    now = time.time()

    if api_key not in REQUEST_LOG:
        REQUEST_LOG[api_key] = []

    REQUEST_LOG[api_key] = [t for t in REQUEST_LOG[api_key] if now - t < WINDOW]

    if len(REQUEST_LOG[api_key]) >= LIMIT:
        return False

    REQUEST_LOG[api_key].append(now)
    return True
