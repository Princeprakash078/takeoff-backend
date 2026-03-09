
from datetime import datetime

USAGE_LOGS = []
STATS = {
    "total_requests": 0,
    "total_tokens": 0,
    "total_cost": 0.0,
    "models": {}
}

def track_usage(event):

    log = {
        "user": event.user,
        "model": event.model,
        "tokens": event.tokens,
        "cost": event.cost,
        "time": str(datetime.now())
    }

    USAGE_LOGS.append(log)

    STATS["total_requests"] += 1
    STATS["total_tokens"] += event.tokens
    STATS["total_cost"] += event.cost

    if event.model not in STATS["models"]:
        STATS["models"][event.model] = 0

    STATS["models"][event.model] += 1

    return {"message": "usage tracked"}


def get_stats():
    return STATS


def get_logs():
    return USAGE_LOGS
