from notifications.models import Notification


def create_comment_notification(comment):
    if comment.user == comment.post.user:
        return

    Notification.objects.create(
        sender=comment.user,
        recipient=comment.post.user,
        category="comment",
        post=comment.post
    )


def delete_comment_notification(comment):
    if comment.user == comment.post.user:
        return

    Notification.objects.filter(
        sender=comment.user,
        recipient=comment.post.user,
        category="comment",
        post=comment.post
    ).delete()