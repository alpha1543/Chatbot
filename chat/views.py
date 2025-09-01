from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponseBadRequest
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from .models import Conversation, Message
from .utils import generate_reply

MAX_CONVOS = 3

@login_required
def chat_home(request):
    conversations = Conversation.objects.filter(user=request.user).order_by('-created_at')
    can_create = conversations.count() < MAX_CONVOS
    return render(request, 'chat/chat.html', {'conversations': conversations, 'can_create': can_create, 'MAX_CONVOS': MAX_CONVOS})

@login_required
def create_conversation(request):
    if request.method != 'POST':
        return HttpResponseBadRequest('POST required')
    if Conversation.objects.filter(user=request.user).count() >= MAX_CONVOS:
        return JsonResponse({'ok': False, 'error': f'Max {MAX_CONVOS} conversations reached. Delete one to create a new conversation.'}, status=400)
    c = Conversation.objects.create(user=request.user, title='New Conversation')
    return JsonResponse({'ok': True, 'id': c.id, 'title': c.title})

@login_required
def rename_conversation(request, convo_id):
    convo = get_object_or_404(Conversation, id=convo_id, user=request.user)
    title = request.POST.get('title','').strip()
    if not title:
        return HttpResponseBadRequest('Title required')
    convo.title = title[:120]
    convo.save()
    return JsonResponse({'ok': True})

@login_required
def delete_conversation(request, convo_id):
    convo = get_object_or_404(Conversation, id=convo_id, user=request.user)
    if request.method != 'POST':
        return HttpResponseBadRequest('POST required')
    convo.delete()
    return JsonResponse({'ok': True})

@login_required
def load_messages(request, convo_id):
    convo = get_object_or_404(Conversation, id=convo_id, user=request.user)
    msgs = list(convo.messages.values('id','role','content','created_at'))
    return JsonResponse({'ok': True, 'messages': msgs, 'title': convo.title})

@login_required
def send_message(request, convo_id):
    convo = get_object_or_404(Conversation, id=convo_id, user=request.user)
    if request.method != 'POST':
        return HttpResponseBadRequest('POST required')
    user_text = request.POST.get('message','').strip()
    if not user_text:
        return HttpResponseBadRequest('Empty message')
    # store user message
    Message.objects.create(conversation=convo, role='user', content=user_text)
    # build gemini history
    hist = []
    for m in convo.messages.all():
        role = 'user' if m.role == 'user' else 'model'
        hist.append({'role': role, 'parts': [{'text': m.content}]})
    # get reply
    try:
        assistant_text = generate_reply(hist, user_text)
    except Exception as e:
        assistant_text = f"Error from Gemini: {e}"
    Message.objects.create(conversation=convo, role='assistant', content=assistant_text)
    return JsonResponse({'ok': True, 'reply': assistant_text})
