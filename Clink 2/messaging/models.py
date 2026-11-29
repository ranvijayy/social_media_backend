from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Conversation(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class ConversationMember(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE , related_name="members")
    user = models.ForeignKey(User, on_delete=models.CASCADE , related_name="conversation_memberships")
    joined_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user','conversation'],name='unique_member')]

    def __str__(self):
      return f"Conversation {self.conversation.id} - {self.user.username}"

class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='message')
    sender = models.ForeignKey(User, on_delete=models.CASCADE , related_name="send_messages")
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"message {self.conversation.id} - {self.sender.username} - {self.text}"


