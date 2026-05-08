import subprocess
import sys
import os

def run_command(command):
    try:
        print(f"Executing: {command}")
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {e}")
        print(f"Stderr: {e.stderr}")
        return False
    return True

def main():
    print("--- Logistics Observability Infrastructure Setup ---")
    
    # Check if Docker is running
    if not run_command("docker info"):
        print("Error: Docker is not running. Please start Docker Desktop and try again.")
        sys.exit(1)
    
    # Spin up containers
    print("Spinning up Prometheus and Grafana...")
    if run_command("docker-compose up -d"):
        print("\nSuccess! Infrastructure is being provisioned.")
        print("Grafana: http://localhost:3000 (admin/admin)")
        print("Prometheus: http://localhost:9090")
    else:
        print("\nFailed to spin up infrastructure. Please check the logs.")

if __name__ == "__main__":
    main()
