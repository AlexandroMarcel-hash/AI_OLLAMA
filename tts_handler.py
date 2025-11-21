import edge_tts
import asyncio
from langdetect import detect

def is_indonesian(text):
    try:
        return detect(text) == "id"
    except:
        return False

def generate_tts(text, filename="output.mp3"):
    voice = "id-ID-GadisNeural" if is_indonesian(text) else "en-US-AriaNeural"
    output_path = f"responses/{filename}"

    async def synthesize():
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_path)

    asyncio.run(synthesize())
    return output_path
