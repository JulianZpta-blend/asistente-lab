import urllib.request
import os

print("TOKEN length:", len(os.environ.get("AWS_SESSION_TOKEN", "")))

try:
    urllib.request.urlopen("https://bedrock-runtime.us-east-1.amazonaws.com", timeout=5)
except Exception as e:
    print("Network test:", e)
