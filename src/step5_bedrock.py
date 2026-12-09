import boto3
import json

# ── 1. Load processed transcript from Step 4 ────────────────
with open("/home/sagemaker-user/bedrock-audio-insights/data/processed_transcript.json", "r") as f:
    data = json.load(f)

transcript = data["full_transcript"]
formatted_lines = data["formatted_lines"]

print("=" * 50)
print("LOADED TRANSCRIPT:")
print("=" * 50)
print(transcript)
print()

# ── 2. Initialize Bedrock Runtime client ────────────────────
bedrock = boto3.client(
    service_name="bedrock-runtime",
    region_name="us-west-2"
)

# ── 3. Format the dialogue for the prompt ───────────────────
formatted_dialogue = "\n".join(
    [f"[{i+1}] {line}" for i, line in enumerate(formatted_lines)]
)

# ── 4. Build the prompt ─────────────────────────────────────
prompt = f"""Here is a transcript of a conversation:

{formatted_dialogue}

Please do the following:
1. Summarize the key points of the conversation
2. Identify the main topics discussed
3. Note any action items or decisions made
"""

# ── 5. Send to Claude on Bedrock ────────────────────────────
print("=" * 50)
print("SENDING TO BEDROCK...")
print("=" * 50)

response = bedrock.invoke_model(
    modelId="us.anthropic.claude-haiku-4-5-20251001-v1:0",
    body=json.dumps({
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 1024,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    })
)

# ── 6. Parse and print the response ─────────────────────────
result = json.loads(response["body"].read())
bedrock_response = result["content"][0]["text"]

print("=" * 50)
print("BEDROCK RESPONSE:")
print("=" * 50)
print(bedrock_response)
print()

# ── 7. Save the final output ─────────────────────────────────
final_output = {
    "original_transcript": transcript,
    "formatted_dialogue": formatted_lines,
    "bedrock_analysis": bedrock_response
}

with open("/home/sagemaker-user/bedrock-audio-insights/data/final_output.json", "w") as f:
    json.dump(final_output, f, indent=2)

print("✓ Final output saved to data/final_output.json")
