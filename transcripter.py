import os, json, subprocess, tempfile
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

results = {}
for creator in os.listdir("videos"):
    path = os.path.join("videos", creator)
    if not os.path.isdir(path):
        continue
    results[creator] = {}
    for vid in os.listdir(path):
        if not vid.endswith(".mp4"):
            continue
        tmp = tempfile.mktemp(suffix=".mp3")
        subprocess.run(["ffmpeg", "-i", os.path.join(path, vid), "-q:a", "0", "-map", "a", tmp, "-y"], capture_output=True)
        with open(tmp, "rb") as f:
            results[creator][vid] = client.audio.transcriptions.create(model="whisper-large-v3", file=f).text
        os.unlink(tmp)

with open("transcriptions.json", "w") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)
