#!/usr/bin/env python3
"""Fetch aggregate GA4 reports and publish a privacy-conscious JSON snapshot."""
from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import DateRange, Dimension, Metric, RunReportRequest
from google.oauth2 import service_account

ROOT = Path(__file__).resolve().parents[1]
SCOPES = ["https://www.googleapis.com/auth/analytics.readonly"]


def report(client, property_id: str, dimensions: list[str], metrics: list[str], limit: int = 100):
    request = RunReportRequest(
        property=f"properties/{property_id}",
        date_ranges=[DateRange(start_date="30daysAgo", end_date="yesterday")],
        dimensions=[Dimension(name=name) for name in dimensions],
        metrics=[Metric(name=name) for name in metrics],
        limit=limit,
    )
    response = client.run_report(request)
    rows = []
    for row in response.rows:
        item = {name: value for name, value in zip(dimensions, [v.value for v in row.dimension_values])}
        for name, value in zip(metrics, [v.value for v in row.metric_values]):
            try:
                item[name] = float(value) if "." in value else int(value)
            except ValueError:
                item[name] = None
        rows.append(item)
    return rows


def build_snapshot(property_id: str, credentials_json: str) -> dict:
    info = json.loads(credentials_json)
    credentials = service_account.Credentials.from_service_account_info(info, scopes=SCOPES)
    client = BetaAnalyticsDataClient(credentials=credentials)

    overview = report(client, property_id, [], [
        "totalUsers", "sessions", "screenPageViews", "engagedSessions",
        "engagementRate", "averageSessionDuration",
    ], limit=1)
    daily = report(client, property_id, ["date"], ["sessions", "totalUsers"], limit=31)
    channels = report(client, property_id, ["sessionDefaultChannelGroup"], ["sessions", "totalUsers", "engagementRate"], limit=20)
    landing = report(client, property_id, ["landingPagePlusQueryString"], ["sessions", "totalUsers"], limit=10)
    devices = report(client, property_id, ["deviceCategory"], ["totalUsers"], limit=10)
    countries = report(client, property_id, ["country"], ["totalUsers"], limit=10)
    summary = overview[0] if overview else {}
    return {
        "schema_version": 1, "status": "ready",
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "date_range": {"start_date": "30 days ago", "end_date": "yesterday"},
        "metrics": {
            "total_users": summary.get("totalUsers", 0),
            "sessions": summary.get("sessions", 0),
            "page_views": summary.get("screenPageViews", 0),
            "engaged_sessions": summary.get("engagedSessions", 0),
            "engagement_rate": summary.get("engagementRate"),
            "average_session_duration": summary.get("averageSessionDuration"),
        },
        "daily": [{"date": row["date"], "sessions": row.get("sessions", 0), "users": row.get("totalUsers", 0)} for row in daily],
        "channels": [{"channel": row["sessionDefaultChannelGroup"], "sessions": row.get("sessions", 0), "users": row.get("totalUsers", 0), "engagement_rate": row.get("engagementRate")} for row in channels],
        "landing_pages": [{"landing_page": row["landingPagePlusQueryString"], "sessions": row.get("sessions", 0), "users": row.get("totalUsers", 0)} for row in landing],
        "devices": [{"device": row["deviceCategory"], "users": row.get("totalUsers", 0)} for row in devices],
        "countries": [{"country": row["country"], "users": row.get("totalUsers", 0)} for row in countries],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "product/public/data/ga4-dashboard.json")
    args = parser.parse_args()
    property_id = os.environ.get("GA4_PROPERTY_ID")
    credentials_json = os.environ.get("GA4_SERVICE_ACCOUNT_JSON")
    if not property_id or not credentials_json:
        raise SystemExit("GA4_PROPERTY_ID and GA4_SERVICE_ACCOUNT_JSON must be configured.")
    payload = build_snapshot(property_id, credentials_json)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "updated_at": payload["updated_at"],
                      "daily_rows": len(payload["daily"]), "channel_rows": len(payload["channels"])}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
