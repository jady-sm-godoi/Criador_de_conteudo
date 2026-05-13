import json
import os

TRANSCRIPTIONS_PATH = os.path.join(os.path.dirname(__file__), "transcriptions.json")


def list_available_creators() -> list[str]:
    """Retorna lista de todos os creators disponíveis."""
    with open(TRANSCRIPTIONS_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return list(data.keys())


def get_transcripts(creator: str) -> str:
    """Retorna todas as transcrições de um creator em formato markdown."""
    with open(TRANSCRIPTIONS_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    if creator not in data:
        return f"Nenhum transcript encontrado para o creator: {creator}"

    transcripts = data[creator]
    result = []
    for video_name, transcript in transcripts.items():
        result.append(f"Transcript: {video_name}\n{transcript}\n")

    return "\n\n".join(result)