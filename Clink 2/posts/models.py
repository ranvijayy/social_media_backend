from django.db import models
from django.contrib.auth.models import User

class Posts(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE ,related_name='post')
    caption = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user.username} - {self.id}"


class Postsimage(models.Model):

    post = models.ForeignKey(Posts, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="posts/")
    def __str__(self):
      return f"Image for post {self.post.id}"


