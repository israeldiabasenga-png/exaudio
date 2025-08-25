from flask import Flask, request, send_file, jsonify
import os
import subprocess
import tempfile

app = Flask(__name__)

# ----------- Route test simple -----------
@app.route("/test", methods=["GET"])
def test():
    return "Serveur audio OK"

# ----------- Route extraction audio -----------
@app.route("/extract_audio", methods=["POST"])
def extract_audio():
    try:
        # Vérifie qu'une vidéo est envoyée
        if "video" not in request.files:
            return jsonify({"error": "Aucune vidéo envoyée"}), 400

        file = request.files["video"]

        # Crée un dossier temporaire pour stocker les fichiers
        os.makedirs("uploads", exist_ok=True)
        video_path = os.path.join("uploads", file.filename)
        file.save(video_path)

        # Nom du fichier audio de sortie
        base_name = os.path.splitext(file.filename)[0]
        audio_path = os.path.join("uploads", f"{base_name}.mp3")

        # Extrait l'audio avec ffmpeg
        cmd = [
            "ffmpeg", "-y", "-i", video_path,
            "-vn",  # no video
            "-acodec", "mp3",
            audio_path
        ]
        subprocess.run(cmd, check=True)

        # Renvoie le fichier audio au client
        return send_file(audio_path, as_attachment=True)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
