import boto3
import os

kwargs = {
    "region_name": os.environ["AWS_REGION"],
    "aws_access_key_id": os.environ["AWS_ACCESS_KEY_ID"],
    "aws_secret_access_key": os.environ["AWS_SECRET_ACCESS_KEY"],
}
if os.environ.get("AWS_SESSION_TOKEN"):
    kwargs["aws_session_token"] = os.environ["AWS_SESSION_TOKEN"]
client = boto3.client("bedrock-runtime", **kwargs)

response = client.converse(
    modelId=os.environ["MODEL_ID"],
    messages=[{"role": "user", "content": [{"text": "hola"}]}],
)

print(response["output"]["message"]["content"][0]["text"])
