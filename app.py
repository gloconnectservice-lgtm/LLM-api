from flask import Flask, jsonify, request
from youtube_video_scraper_api import Scraper

app = Flask(__name__)
scraper = Scraper()

@app.route("/")
def home():
    return jsonify({"status": "ok", "service": "youtube-scraper-api"})

@app.route("/scrape")
def scrape():
    query = request.args.get("query", "")
    if not query:
        return jsonify({"error": "paramètre 'query' manquant"}), 400
    return jsonify(scraper.scrape(query))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
