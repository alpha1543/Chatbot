import os
import google.generativeai as genai
from django.conf import settings

def get_gemini_client():
    api_key = settings.GEMINI_API_KEY or os.getenv('GEMINI_API_KEY', '')
    if not api_key:
        raise RuntimeError('GEMINI_API_KEY not set. Put it in .env or environment.')
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    return model

def generate_reply(history, user_text):
    # history: list of dicts [{role:'user'|'model', 'parts':[{'text':...}]}]
    model = get_gemini_client()
    chat = model.start_chat(history=history)
    resp = chat.send_message(user_text)
    return resp.text.strip() if hasattr(resp, 'text') and resp.text else '(no reply)'
