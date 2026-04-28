import requests
from llm_service.config.settings import settings

def list_deployments():
    endpoint = settings.AZURE_OPENAI_ENDPOINT
    api_key = settings.AZURE_OPENAI_API_KEY
    api_version = "2023-05-15" # Management API version might differ, but let's try this or the one in settings

    if not endpoint or not api_key:
        print("Error: AZURE_OPENAI_ENDPOINT or AZURE_OPENAI_API_KEY not set.")
        return

    # Remove trailing slash if present
    endpoint = endpoint.rstrip("/")
    
    url = f"{endpoint}/openai/deployments?api-version={api_version}"
    
    headers = {
        "api-key": api_key
    }
    
    with open("deployments.txt", "w") as f:
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            deployments = response.json()
            
            f.write("Available Deployments:\n")
            for dep in deployments.get("data", []):
                f.write(f"- ID: {dep['id']}, Model: {dep['model']}\n")
                
        except Exception as e:
            f.write(f"Error listing deployments: {e}\n")
            # Try with the version from settings just in case
            try:
                f.write(f"Retrying with version {settings.AZURE_OPENAI_API_VERSION}...\n")
                url = f"{endpoint}/openai/deployments?api-version={settings.AZURE_OPENAI_API_VERSION}"
                response = requests.get(url, headers=headers)
                response.raise_for_status()
                deployments = response.json()
                for dep in deployments.get("data", []):
                    f.write(f"- ID: {dep['id']}, Model: {dep['model']}\n")
            except Exception as e2:
                f.write(f"Retry failed: {e2}\n")

if __name__ == "__main__":
    list_deployments()
