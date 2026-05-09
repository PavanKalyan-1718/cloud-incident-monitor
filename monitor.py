from datetime import datetime, timezone
import json

SERVICES = [
    {"name": "api-gateway", "region": "us-east-1", "latency_ms": 81, "status": "healthy"},
    {"name": "orders-lambda", "region": "us-east-1", "latency_ms": 128, "status": "healthy"},
    {"name": "payments-worker", "region": "us-west-2", "latency_ms": 940, "status": "degraded"},
    {"name": "support-dashboard", "region": "eastus", "latency_ms": 0, "status": "down"},
]


def summarize(services: list[dict]) -> dict:
    incident_services = [service for service in services if service["status"] != "healthy"]
    severity = "critical" if any(service["status"] == "down" for service in incident_services) else "warning"
    return {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "serviceCount": len(services),
        "incidentCount": len(incident_services),
        "severity": severity if incident_services else "normal",
        "affectedServices": incident_services,
    }


def main() -> None:
    report = summarize(SERVICES)
    print("Cloud Incident Monitor")
    print("=" * 22)
    print(f"Severity: {report['severity']}")
    print(f"Incident Count: {report['incidentCount']}")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
