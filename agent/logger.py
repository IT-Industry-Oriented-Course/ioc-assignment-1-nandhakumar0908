import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("logs/audit_log.jsonl")

def log_event(event_type: str, data: dict):
    """
    Write audit log as JSON line (JSONL format)
    """
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "event_type": event_type,
        "data": data
    }

    LOG_FILE.parent.mkdir(exist_ok=True)

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(log_entry) + "\n")
