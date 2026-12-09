
import json

# Load the transcript JSON
with open("/home/sagemaker-user/bedrock-audio-insights/data/asrOutput.json", "r") as f:
    data = json.load(f)

# ── 1. Extract full transcript ──────────────────────────────
transcript = data["results"]["transcripts"][0]["transcript"]
print("=" * 50)
print("FULL TRANSCRIPT:")
print("=" * 50)
print(transcript)
print()

# ── 2. Extract words with timestamps ───────────────────────
items = data["results"]["items"]
words = []
for item in items:
    if item["type"] == "pronunciation":
        words.append({
            "word": item["alternatives"][0]["content"],
            "start": item["start_time"],
            "end": item["end_time"],
            "confidence": item["alternatives"][0]["confidence"]
        })

# ── 3. Handle punctuation ───────────────────────────────────
formatted_lines = []
current_sentence = []

for item in items:
    content = item["alternatives"][0]["content"]
    if item["type"] == "punctuation":
        if current_sentence:
            current_sentence[-1] += content
    else:
        current_sentence.append(content)
        if content in [".", "?", "!"]:
            formatted_lines.append(" ".join(current_sentence))
            current_sentence = []

if current_sentence:
    formatted_lines.append(" ".join(current_sentence))

# ── 4. Print formatted dialogue ─────────────────────────────
print("=" * 50)
print("FORMATTED DIALOGUE:")
print("=" * 50)
for i, line in enumerate(formatted_lines, 1):
    print(f"[{i}] {line}")
print()

# ── 5. Save formatted transcript for Step 5 ─────────────────
output = {
    "full_transcript": transcript,
    "formatted_lines": formatted_lines,
    "words": words
}

with open("/home/sagemaker-user/bedrock-audio-insights/data/processed_transcript.json", "w") as f:
    json.dump(output, f, indent=2)

print("✓ Processed transcript saved to data/processed_transcript.json")
