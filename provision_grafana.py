import requests
import json
import time

GRAFANA_URL = "http://localhost:3000"
GRAFANA_USER = "admin"
GRAFANA_PASS = "admin"

def create_data_source():
    print("Step 1: Provisioning Prometheus Data Source...")
    url = f"{GRAFANA_URL}/api/datasources"
    payload = {
        "name": "Prometheus",
        "type": "prometheus",
        "url": "http://prometheus:9090",
        "access": "proxy",
        "basicAuth": False,
        "isDefault": True
    }
    response = requests.post(url, json=payload, auth=(GRAFANA_USER, GRAFANA_PASS))
    if response.status_code == 200:
        print("✅ Data Source created successfully.")
    elif response.status_code == 409:
        print("ℹ️ Data Source already exists.")
    else:
        print(f"❌ Failed to create Data Source: {response.text}")

def create_dashboard():
    print("Step 2: Provisioning Logistics Monitoring Dashboard...")
    url = f"{GRAFANA_URL}/api/dashboards/db"
    
    # Dashboard JSON Model
    dashboard_model = {
        "dashboard": {
            "id": None,
            "title": "Logistics Observability Dashboard (AI-Optimized)",
            "tags": ["logistics", "sre"],
            "timezone": "browser",
            "panels": [
                {
                    "title": "Regional Delivery Failure Analysis",
                    "type": "bargauge",
                    "gridPos": {"h": 8, "w": 12, "x": 0, "y": 0},
                    "targets": [
                        {
                            "expr": "sum by (region, reason) (logistics_failed_deliveries_total)",
                            "refId": "A"
                        }
                    ],
                    "options": {
                        "displayMode": "gradient",
                        "orientation": "horizontal"
                    }
                },
                {
                    "title": "API Latency - P95 (SRE Standard)",
                    "type": "timeseries",
                    "gridPos": {"h": 8, "w": 12, "x": 12, "y": 0},
                    "targets": [
                        {
                            "expr": "histogram_quantile(0.95, sum by (le, api_endpoint) (rate(logistics_api_latency_seconds_bucket[5m])))",
                            "legendFormat": "{{api_endpoint}}",
                            "refId": "A"
                        }
                    ]
                },
                {
                    "title": "Route Engine Health Status",
                    "type": "stat",
                    "gridPos": {"h": 4, "w": 24, "x": 0, "y": 8},
                    "targets": [
                        {
                            "expr": "sum by (engine_version) (logistics_route_processing_failures_total)",
                            "refId": "A"
                        }
                    ],
                    "fieldConfig": {
                        "defaults": {
                            "thresholds": {
                                "mode": "absolute",
                                "steps": [
                                    {"color": "green", "value": None},
                                    {"color": "red", "value": 5}
                                ]
                            }
                        }
                    }
                }
            ],
            "schemaVersion": 38,
            "refresh": "5s"
        },
        "overwrite": True
    }
    
    response = requests.post(url, json=dashboard_model, auth=(GRAFANA_USER, GRAFANA_PASS))
    if response.status_code == 200:
        print("✅ Dashboard created successfully!")
        print(f"🔗 View it here: {GRAFANA_URL}/dashboards")
    else:
        print(f"❌ Failed to create Dashboard: {response.text}")

if __name__ == "__main__":
    # Wait a moment for Grafana to be ready
    create_data_source()
    create_dashboard()
