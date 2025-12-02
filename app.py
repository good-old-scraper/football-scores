import os
from datetime import datetime

from flask import Flask, jsonify, render_template, request
import requests


def create_app():
    app = Flask(__name__)

    # Configuration: replace these with your actual API details
    app.config["FOOTY_API_BASE_URL"] = os.getenv(
        "FOOTY_API_BASE_URL",
        "https://example.com/premier-league-api",  # TODO: replace with real base URL
    )
    app.config["FOOTY_API_KEY"] = os.getenv("FOOTY_API_KEY", "YOUR_API_KEY_HERE")

    @app.route("/")
    def index():
        """Render main UI."""
        return render_template("index.html")

    @app.route("/api/scores")
    def api_scores():
        """Proxy endpoint that passes filters to the upstream football API."""

        # Extract filters from query params
        team = request.args.get("team")
        date_from = request.args.get("date_from")
        date_to = request.args.get("date_to")

        # Optional: basic validation
        for label, value in (("date_from", date_from), ("date_to", date_to)):
            if value:
                try:
                    datetime.strptime(value, "%Y-%m-%d")
                except ValueError:
                    return (
                        jsonify({"error": f"Invalid {label} format, expected YYYY-MM-DD"}),
                        400,
                    )

        # Build request to the real API
        base_url = app.config["FOOTY_API_BASE_URL"].rstrip("/")
        # NOTE: You will likely need to adapt this path and params
        upstream_url = f"{base_url}/matches"

        headers = {
            "Accept": "application/json",
        }
        api_key = app.config["FOOTY_API_KEY"]
        if api_key and api_key != "YOUR_API_KEY_HERE":
            # Typical patterns: header or query param – adjust to your API
            headers["Authorization"] = f"Bearer {api_key}"

        params = {}
        if team:
            params["team"] = team
        if date_from:
            params["date_from"] = date_from
        if date_to:
            params["date_to"] = date_to

        try:
            resp = requests.get(upstream_url, headers=headers, params=params, timeout=10)
        except requests.RequestException as exc:
            return jsonify({"error": "Failed to contact scores API", "details": str(exc)}), 502

        if not resp.ok:
            return (
                jsonify(
                    {
                        "error": "Upstream API error",
                        "status_code": resp.status_code,
                        "body": safe_json(resp),
                    }
                ),
                502,
            )

        data = safe_json(resp)
        # Optionally normalize data shape here so frontend can be simple
        return jsonify({"matches": data})

    return app


def safe_json(resp: requests.Response):
    try:
        return resp.json()
    except ValueError:
        return resp.text


if __name__ == "__main__":
    flask_app = create_app()
    flask_app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)


