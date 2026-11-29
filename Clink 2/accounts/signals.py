from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profiles
from notifications.models import Notification
from social.models import Follow

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profiles.objects.get_or_create(user=instance)

@receiver(post_save, sender=Follow)
def follow_notify(sender, instance, created, **kwargs):
    if created:
        Notification.objects.create(
            sender=instance.follower,
            recipient=instance.following,
            category="follow",
            
        )


