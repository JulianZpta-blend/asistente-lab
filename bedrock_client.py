import os
import boto3
from prompts import SYSTEM_PROMPT


def _get_client():
    kwargs = {
        "region_name": os.environ["AWS_REGION"],
        "aws_access_key_id": os.environ["AWS_ACCESS_KEY_ID"],
        "aws_secret_access_key": os.environ["AWS_SECRET_ACCESS_KEY"],
    }
    if os.environ.get("AWS_SESSION_TOKEN"):
        kwargs["aws_session_token"] = os.environ["AWS_SESSION_TOKEN"]
    return boto3.client("bedrock-runtime", **kwargs)


def invoke_model(messages: list[dict]) -> str:
    """
    Sends the conversation history to Amazon Bedrock and returns the assistant reply.

    Args:
        messages: List of {"role": "user"|"assistant", "content": str} dicts.

    Returns:
        The assistant's text response.
    """
    client = _get_client()
    model_id = os.environ["MODEL_ID"]

    bedrock_messages = [
        {"role": m["role"], "content": [{"text": m["content"]}]}
        for m in messages
    ]

    response = client.converse(
        modelId=model_id,
        system=[{"text": SYSTEM_PROMPT}],
        messages=bedrock_messages,
        inferenceConfig={
            "maxTokens": 2048,
            "temperature": 0.3,
        },
    )

    return response["output"]["message"]["content"][0]["text"]
