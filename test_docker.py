import boto3
import os

print("MODEL:", os.environ.get("MODEL_ID"))
print("REGION:", os.environ.get("AWS_REGION"))
print("KEY:", os.environ.get("AWS_ACCESS_KEY_ID", "NO KEY")[:10])
print("TOKEN:", "SI" if os.environ.get("AWS_SESSION_TOKEN") else "NO")

client = boto3.client(
    "bedrock-runtime",
    region_name=os.environ["AWS_REGION"],
    aws_access_key_id=os.environ["AWS_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["AWS_SECRET_ACCESS_KEY"],
    aws_session_token=os.environ.get("AWS_SESSION_TOKEN"),
)

response = client.converse(
    modelId=os.environ["MODEL_ID"],
    messages=[{"role": "user", "content": [{"text": "hola"}]}],
)
print(response["output"]["message"]["content"][0]["text"])
