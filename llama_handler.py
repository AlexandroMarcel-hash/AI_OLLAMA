import requests
from utils import convert_speech_to_text

def ask_ai_llama3(text_prompt):
    prompt = (
        f"Kamu adalah asisten AI cerdas yang menjawab pertanyaan dalam bahasa yang sama seperti pertanyaannya. "
        f"Berikan jawaban yang jelas, akurat, dan langsung ke intinya.\n\n"
        f"Pertanyaan:\n{text_prompt}\n\nJawaban:"
    )

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3:latest",
            "prompt": prompt,
            "stream": False
        }
    )

    try:
        data = response.json()
        return data.get("response", "Tidak ada respons dari LLaMA3")
    except Exception as e:
        return f"Terjadi kesalahan saat memproses permintaan: {str(e)}"
    
def process_voice(file_path):
    text = convert_speech_to_text(file_path)
    return ask_ai_llama3(text)

def translate_to_english(text):
    prompt = f"Translate this to English:\n{text}"
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3:latest",
            "prompt": prompt,
            "stream": False
        }
    )
    data = response.json()
    return data.get("response", "Translation failed.")

