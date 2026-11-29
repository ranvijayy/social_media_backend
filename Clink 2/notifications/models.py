from django.db import models
from django.contrib.auth.models import User
from posts.models import Posts

# Create your models here.
class Notification(models.Model):
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='noti_reciever')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='noti_send')
    category_type = [("like","Like"),("follow","Follow"),("comment","comment")]
    category = models.CharField(max_length=30,choices=category_type)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    post = models.ForeignKey(
        Posts,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="notifications"
    )

    def __str__(self):
        return str(self.recipient.username)





    