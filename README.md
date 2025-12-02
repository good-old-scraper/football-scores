## Premier League Scores – Flask Demo

This is a small Flask app that shows Premier League scores with a modern, filterable UI.

### Setup

1. **Create a virtualenv (optional but recommended):**

```bash
cd /Users/althughes/Downloads/goold-old-scraper
python -m venv .venv
source .venv/bin/activate
```

2. **Install dependencies:**

```bash
pip install -r requirements.txt
```

3. **Configure your API:**

In `app.py`, set:

- `FOOTY_API_BASE_URL` – base URL of your Premier League scores API  
- `FOOTY_API_KEY` – your API key (or remove if not needed)

You can either:

- Edit the defaults directly in `app.py`, **or**
- Export environment variables:

```bash
export FOOTY_API_BASE_URL="https://your-real-api.example.com"
export FOOTY_API_KEY="your-real-key"
```

Adapt the `/api/scores` route in `app.py` if your provider uses a different path or query param names.

4. **Run the app:**

```bash
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

### Frontend features

- Filter by **team** (free-text) and **date range**
- Clean, responsive layout
- Matches list showing:
  - Date/time
  - Status
  - Home/away team names and scores


