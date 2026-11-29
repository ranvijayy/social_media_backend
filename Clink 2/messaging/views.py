
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.contrib import messages

from .models import Conversation, ConversationMember, Message


@login_required
def conversation_list(request):
    memberships = (
        ConversationMember.objects
        .filter(user=request.user)
        .select_related('conversation')
        .order_by('-conversation__updated_at')
    )

    conversations = [
        membership.conversation for membership in memberships
    ]

    return render(
        request,
        'message/conversation_list.html',
        {'conversations': conversations}
    )


@login_required
def start_conversation(request, user_id):
    other_user = get_object_or_404(User, pk=user_id)

    if other_user == request.user:
        messages.error(request, "You cannot message yourself.")
        return redirect('user_posts', pk=other_user.pk)

    # Find a conversation shared by both users
    my_conversations = ConversationMember.objects.filter(
        user=request.user
    ).values_list('conversation_id', flat=True)

    other_conversations = ConversationMember.objects.filter(
        user=other_user,
        conversation_id__in=my_conversations
    ).values_list('conversation_id', flat=True)

    conversation = None

    # Reuse a one-to-one conversation if it exists
    for conversation_id in other_conversations:
        member_count = ConversationMember.objects.filter(
            conversation_id=conversation_id
        ).count()

        if member_count == 2:
            conversation = Conversation.objects.get(pk=conversation_id)
            break

    if conversation is None:
        conversation = Conversation.objects.create()

        ConversationMember.objects.create(
            conversation=conversation,
            user=request.user
        )
        ConversationMember.objects.create(
            conversation=conversation,
            user=other_user
        )

    return redirect('chat_detail', conversation_id=conversation.pk)


@login_required
def chat_detail(request, conversation_id):
    conversation = get_object_or_404(
        Conversation,
        pk=conversation_id,
        members__user=request.user
    )

    chat_messages = (
        Message.objects
        .filter(conversation=conversation)
        .select_related('sender')
        .order_by('created_at')
    )

    if request.method == 'POST':
        text = request.POST.get('text', '').strip()

        if text:
            Message.objects.create(
                conversation=conversation,
                sender=request.user,
                text=text
            )

            conversation.save()  # Update updated_at
            return redirect(
                'chat_detail',
                conversation_id=conversation.pk
            )

        messages.error(request, "Message cannot be empty.")

    members = ConversationMember.objects.filter(
        conversation=conversation
    ).select_related('user')

    return render(
        request,
        'message/chat_detail.html',
        {
            'conversation': conversation,
            'chat_messages': chat_messages,
            'members': members,
        }
    )


@login_required
@require_POST
def send_message(request, conversation_id):
    conversation = get_object_or_404(
        Conversation,
        pk=conversation_id,
        members__user=request.user
    )

    text = request.POST.get('text', '').strip()

    if not text:
        messages.error(request, "Message cannot be empty.")
    else:
        Message.objects.create(
            conversation=conversation,
            sender=request.user,
            text=text
        )
        conversation.save()

    return redirect(
        'chat_detail',
        conversation_id=conversation.pk
    )

