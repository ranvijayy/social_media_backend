from django.db import models



from django.db import models
from django.contrib.auth.models import User


class Follow(models.Model):
    follower = models.ForeignKey(User,on_delete=models.CASCADE,related_name='following_users')

    following = models.ForeignKey(User,on_delete=models.CASCADE,related_name='follower_users')

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['follower', 'following'],name='unique_follow')]

    def __str__(self):
        return f"{self.follower.username} follows {self.following.username}"