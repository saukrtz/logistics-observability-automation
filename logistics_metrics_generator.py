import http.server
import random
import time
from prometheus_client import start_http_server, Counter, Histogram

# Define Logistics Metrics
FAILED_DELIVERIES = Counter(
    'logistics_failed_deliveries_total', 
    'Total number of failed deliveries',
    ['region', 'reason']
)

API_LATENCY = Histogram(
    'logistics_api_latency_seconds', 
    'Latency of logistics routing APIs',
    ['api_endpoint']
)

ROUTE_PROCESSING_FAILURES = Counter(
    'logistics_route_processing_failures_total', 
    'Total number of route processing failures',
    ['engine_version']
)

def simulate_logistics_events():
    regions = ['North', 'South', 'East', 'West']
    reasons = ['Address Not Found', 'Recipient Unavailable', 'Vehicle Breakdown']
    api_endpoints = ['/v1/route/optimize', '/v1/address/validate', '/v1/driver/assign']
    engines = ['v2.1-stable', 'v2.2-beta']

    while True:
        # Simulate Failed Deliveries (Low frequency)
        if random.random() < 0.1:
            FAILED_DELIVERIES.labels(
                region=random.choice(regions),
                reason=random.choice(reasons)
            ).inc()

        # Simulate API Latency (Constant flow)
        endpoint = random.choice(api_endpoints)
        latency = random.uniform(0.05, 0.5) 
        # Add some spikes
        if random.random() < 0.05:
            latency += random.uniform(1.0, 3.0)
        API_LATENCY.labels(api_endpoint=endpoint).observe(latency)

        # Simulate Route Failures (Rare)
        if random.random() < 0.02:
            ROUTE_PROCESSING_FAILURES.labels(
                engine_version=random.choice(engines)
            ).inc()

        time.sleep(1)

if __name__ == '__main__':
    # Start Prometheus Metrics Server on port 8081
    print("Logistics Metrics Generator started on port 8081...")
    start_http_server(8081)
    simulate_logistics_events()
