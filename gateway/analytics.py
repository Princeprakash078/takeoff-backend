
from datetime import datetime

usage_stats = {
    "total_requests": 0,
    "models_used": {},
    "last_request": None
}

def track_request(model):
    usage_stats["total_requests"] += 1

    if model not in usage_stats["models_used"]:
        usage_stats["models_used"][model] = 0

    usage_stats["models_used"][model] += 1
    usage_stats["last_request"] = str(datetime.now())

def get_metrics():
    return usage_stats
