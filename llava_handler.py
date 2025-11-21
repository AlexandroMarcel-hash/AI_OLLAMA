import base64
import requests

def describe_image_llava(image_path):
    with open(image_path, "rb") as f:
        encoded_image = base64.b64encode(f.read()).decode("utf-8")

    payload = {
        "model": "llava:latest",
        "prompt": "Lihat gambar ini dan deskripsikan apa yang terlihat, termasuk jika itu merupakan dokumen, pemandangan, orang, atau teks. Jelaskan dengan Bahasa Indonesia secara detail.",
        "images": [encoded_image],
        "stream": False
    }

    try:
        response = requests.post("http://localhost:11434/api/generate", json=payload)
        response.raise_for_status()  # error kalau status != 200
        data = response.json()
        return data.get("response", "Tidak ada respons dari LLaVA")
    except requests.exceptions.RequestException as e:
        return f"Gagal menghubungi LLaVA: {e}\n\nDetail: {response.text if 'response' in locals() else ''}"
