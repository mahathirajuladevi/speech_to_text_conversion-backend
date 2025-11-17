from flask import Flask, request, jsonify
from flask_cors import CORS
import speech_recognition as sr
import tempfile
from pydub import AudioSegment

app = Flask(__name__)
CORS(app)

@app.route('/transcribe', methods=['POST'])
def transcribe_audio():
    if 'audio' not in request.files:
        return jsonify({"error": "No audio file received"}), 400

    audio_file = request.files['audio']
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".webm") as temp_webm:
            audio_file.save(temp_webm.name)

        # Convert webm → wav
        wav_path = temp_webm.name.replace(".webm", ".wav")
        AudioSegment.from_file(temp_webm.name, format="webm").export(wav_path, format="wav")

        recognizer = sr.Recognizer()
        with sr.AudioFile(wav_path) as source:
            audio_data = recognizer.record(source)

        text = recognizer.recognize_google(audio_data)
        return jsonify({"text": text})

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Speech-to-Text Backend Running!")
    app.run(debug=True)
