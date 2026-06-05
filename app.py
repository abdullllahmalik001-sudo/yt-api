from flask import Flask, jsonify, request
import yt_dlp

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"status": "YT API Running ✅"})

@app.route('/info')
def get_info():
    url = request.args.get('url')
    if not url:
        return jsonify({"error": "URL do ?url=..."}), 400
    try:
        opts = {'quiet': True, 'skip_download': True}
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=False)
        return jsonify({
            "title": info.get('title'),
            "duration": info.get('duration'),
            "views": info.get('view_count'),
            "thumbnail": info.get('thumbnail'),
            "uploader": info.get('uploader')
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500
