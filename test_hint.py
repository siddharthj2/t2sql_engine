import requests
import json

url = "http://localhost:8000/chat"
# This query assumes 'web_returns' table exists but we use a wrong column name to trigger a hint
# Based on user's screenshot: wp.wp_web_page_url does not exist, hint suggests wp_web_page_sk
payload = {"query": "SELECT wp.wp_web_page_url FROM web_returns wr JOIN web_sales ws ON wr.wr_item_sk = ws.ws_item_sk JOIN web_page wp ON ws.ws_web_page_sk = wp.wp_web_page_sk"}
# We need to bypass the agent and hit the executor directly or just ask the agent a question that leads to this.
# Since we can't easily force the agent to run EXACTLY this bad query without it trying to fix it, 
# we will rely on the agent *trying* to generate it and failing, then checking the logs or response.
# Actually, better to just ask the question from the screenshot if possible, or a similar one.
# User's query in screenshot seems to be about "web returns" and "web page".

payload = {"query": "Show me total returns by web page url"} 
headers = {"Content-Type": "application/json"}

try:
    response = requests.post(url, json=payload, headers=headers)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
