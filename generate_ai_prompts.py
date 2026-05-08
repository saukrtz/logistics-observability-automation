import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def generate_ai_prompts():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: GROQ_API_KEY not found in .env file.")
        return

    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    prompt_content = """
    Act as a Senior SRE and Observability Architect. 
    I have a Prometheus data source with the following metrics:
    - logistics_failed_deliveries_total {region, reason}
    - logistics_api_latency_seconds_bucket {api_endpoint}
    - logistics_route_processing_failures_total {engine_version}

    I need to generate a dashboard using Grafana AI Assist. 
    Please provide 3 high-quality, professional natural language prompts that I can use in Grafana's 'Generate Panel' or 'Generate Dashboard' feature.
    The prompts should be specific, mention the metrics, suggest the visualization type (Time series, Bar gauge, Heatmap), and include professional titles and descriptions.
    Focus on:
    1. A summary of failed deliveries by region.
    2. A latency heatmap or p99 trend for API endpoints.
    3. A health check overview for route processing engines.
    """

    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant that generates technical prompts for Grafana AI Assist."},
            {"role": "user", "content": prompt_content}
        ],
        "temperature": 0.7
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        print("\n--- AI-Generated Prompts for Grafana Assist ---")
        print(result['choices'][0]['message']['content'])
    except Exception as e:
        print(f"Error calling Groq API: {e}")

if __name__ == "__main__":
    generate_ai_prompts()
