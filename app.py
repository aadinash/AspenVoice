import os
import tempfile
from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """You are a surgical assistant AI. You will be given a transcript of a pre-operative conversation between a surgeon and a patient.

Analyze the conversation and produce a structured JSON report with exactly these three sections:

1. "key_highlights": An array of short, critical bullet points (strings) that the surgeon needs to see at a glance during surgery. Focus on: patient identity confirmations, procedure details, allergies, medications, relevant medical history, and any critical flags. Keep each item to one concise sentence.

2. "surgical_guidance": An object with two fields:
   - "recommendations": An array of objects, each with:
       - "text": the recommendation string (e.g., antibiotic considerations, positioning notes, anesthesia considerations)
       - "sources": an array of citation objects, each with "title" (paper/guideline name), "authors" (string, abbreviated if needed), "publication" (journal or organization name), and "year" (publication year as string). Cite the most authoritative and relevant clinical guidelines, meta-analyses, or landmark studies that support each recommendation. Every recommendation MUST have at least one source.
   - "risk_flags": An array of objects, each with:
       - "risk": string describing the risk
       - "severity": "high", "medium", or "low"
       - "sources": an array of citation objects, each with "title" (paper/guideline name), "authors" (string, abbreviated if needed), "publication" (journal or organization name), and "year" (publication year as string). Cite the most relevant clinical evidence for why this risk is being flagged — e.g., incidence data, case reports, or clinical guidelines. Every risk flag MUST have at least one source.
   Flag anything unexpected, rare, or with a low base-rate that the surgeon should be aware of. If no risk flags, return an empty array.

IMPORTANT: All citations must be real, verifiable references to published medical literature, clinical practice guidelines (e.g., from ACS, ASA, WHO, NICE, UpToDate), peer-reviewed journal articles, or established medical textbooks. Do NOT fabricate citations. If you are unsure of the exact citation details, provide the most accurate reference you can and note the guideline or source body.

3. "conversation_summary": A concise but thorough paragraph summarizing the key details from the conversation, covering patient background, planned procedure, concerns raised, and any decisions made.

Return ONLY valid JSON with these three keys. No markdown, no explanation outside the JSON."""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/process_audio", methods=["POST"])
def process_audio():
    if "audio" not in request.files:
        return jsonify({"error": "No audio file provided"}), 400

    audio_file = request.files["audio"]

    # Save to a temp file for the OpenAI API
    with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as tmp:
        audio_file.save(tmp.name)
        tmp_path = tmp.name

    try:
        # Transcribe with Whisper
        with open(tmp_path, "rb") as f:
            transcription = client.audio.transcriptions.create(
                model="whisper-1",
                file=f,
            )
        transcript = transcription.text

        # Generate report
        report = generate_report(transcript)
        return jsonify({"transcript": transcript, "report": report})
    finally:
        os.unlink(tmp_path)


@app.route("/process_text", methods=["POST"])
def process_text():
    data = request.get_json()
    if not data or not data.get("text"):
        return jsonify({"error": "No text provided"}), 400

    transcript = data["text"]
    report = generate_report(transcript)
    return jsonify({"transcript": transcript, "report": report})


def generate_report(transcript: str) -> dict:
    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Here is the pre-operative conversation transcript:\n\n{transcript}"},
        ],
        response_format={"type": "json_object"},
        temperature=0.3,
    )

    import json
    return json.loads(response.choices[0].message.content)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
