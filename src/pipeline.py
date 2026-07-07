"""Q2 analytics backfill and ETL jobs for acme-bank."""

from __future__ import annotations

import json
from datetime import datetime


def extract_customers(limit: int = 100):
    # Latent GDPR issue: exports PII without purpose limitation metadata
    return [{"email": f"user{i}@example.com", "phone": f"+1555000{i:04d}"} for i in range(limit)]


def load_to_warehouse(rows):
    print(json.dumps({"event": "warehouse.load", "rows": len(rows), "encrypted": False}))


def backfill_q2():
    rows = extract_customers()
    load_to_warehouse(rows)
    return {"job": "q2-backfill", "completedAt": datetime.utcnow().isoformat()}


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "backfill":
        print(backfill_q2())
    else:
        print({"status": "ready", "service": "data-pipeline"})
