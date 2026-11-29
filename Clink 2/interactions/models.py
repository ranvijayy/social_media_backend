from django.db import models
from posts.models import Posts
from django.contrib.auth. models import User


class Comments(models.Model):
    post = models.ForeignKey(Posts, on_delete=models.CASCADE ,related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='User_comments')
    comment = models.TextField()
    comment_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.post}"


class Like(models.Model):
    post = models.ForeignKey(Posts, on_delete=models.CASCADE ,related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_likes')
    time = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "post"],name="unique_user_post_like")]

    def __str__(self):
        return f"{self.user.username} likes {self.post}"

