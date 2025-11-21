from flask import Flask, request, render_template, send_file 
import os 
from llava_handler import describe_image_llava
from llama_handler import ask_ai_llama3
from tts_handler import generate_tts
from utils import convert_speech_to_text
from langdetect import detect


app = Flask(__name__)
os.makedirs("uploads", exist_ok=True)
os.makedirs("responses", exist_ok=True)

@app.route('/') #
def home():
    return render_template("index.html") 

@app.route('/ui') 
def ui_index():
    return render_template("index.html")

@app.route('/image-form') 
def image_form():
    return render_template("upload_image.html")

@app.route('/ask-ai')
def ask_ai():
    return render_template("ask_ai.html")

@app.route('/ask-ai', methods=['POST'])
def handle_ai():
    if 'audio_data' in request.files:
        audio = request.files['audio_data']
        path = os.path.join("uploads", "mic_input.wav")
        audio.save(path)
        question = convert_speech_to_text(path)
    else:
        question = request.form.get("question", "")

    if not question:
        return render_template("result.html", label="Kesalahan", result="Pertanyaan kosong.", audio_path=None)

    response = ask_ai_llama3(question)
    tts_path = generate_tts(response, "ai_combined.mp3")
    return render_template("result.html", label="Jawaban AI", result=response, audio_path=f"/audio/{os.path.basename(tts_path)}")

@app.route('/upload-image', methods=['POST'])
def upload_image():
    image = request.files['image'] 
    path = os.path.join("uploads", image.filename)
    image.save(path)
    desc = describe_image_llava(path)
    tts_path = generate_tts(desc, "img_description.mp3")
    return render_template("result.html", label="Deskripsi Gambar", result=desc, audio_path=f"/audio/{os.path.basename(tts_path)}")

@app.route('/audio/<filename>')
def serve_audio(filename):
    return send_file(f"responses/{filename}", as_attachment=False)

if __name__ == '__main__':
    app.run(debug=True)