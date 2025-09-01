# CyberChat — Django + Gemini Chatbot

A minimal, production-ready starter that meets your requirements:

- Email+password signup and signin (custom user model).
- After login, users get a chatbot UI with profile and logout.
- Limit: max **3 conversations** per user. To start a new one, delete old conversations.
- Uses **Google Gemini** API (`gemini-1.5-flash`) via `google-generativeai`.
- Modern "cyber" dark-neon front-end (Tailwind CDN) served by Django templates.
- Ready to run locally with `.env` file.

## Quickstart

```bash
# 1) Create & activate a virtualenv (recommended)
python -m venv venv
# Windows PowerShell:
venv\Scripts\Activate.ps1
# macOS/Linux:
# source venv/bin/activate

# 2) Install deps
pip install -r requirements.txt

# 3) Configure environment
cp .env.example .env
# then open .env and set GEMINI_API_KEY to your key

# 4) Run database migrations
python manage.py migrate

# 5) Create a superuser (optional, for admin)
python manage.py createsuperuser

# 6) Start the server
python manage.py runserver
```

Open http://127.0.0.1:8000 to see the app.

## Notes

- This app caps each user at **3 concurrent conversations**. If you already have 3, the “New Conversation” button will be disabled until you delete one.
- The chatbot uses Gemini `gemini-1.5-flash`. You can change the model name in `chat/utils.py`.
- For production, set `DEBUG=False` in `core/settings.py` and configure `ALLOWED_HOSTS`, static files, and a proper database.
- The styling uses Tailwind via CDN for simplicity. For stricter CSP or offline builds, integrate Tailwind through a build pipeline.

## Folder Structure

```
cyberchat/
├─ core/               # Project settings/URLs
├─ accounts/           # Custom user model, auth views
├─ chat/               # Conversations, messages, Gemini
├─ templates/          # HTML templates
└─ static/             # Static assets (CSS/JS)
```
