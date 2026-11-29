from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Comments,Like
from posts.models import Posts
from django.views.decorators.http import require_POST
from django.core.exceptions import PermissionDenied
from notifications.models import Notification
from notifications.services import create_comment_notification,delete_comment_notification


@login_required
@require_POST
def add_comment(request, pk):
    post = get_object_or_404(Posts, pk=pk)

    if request.method == 'POST':
        comment_text = request.POST.get('comment', '').strip()

        if comment_text:
            comment = Comments.objects.create(post=post,user=request.user,comment=comment_text)
            create_comment_notification(comment)


        return redirect('post_detail', pk=post.pk)

    return redirect('post_detail', pk=post.pk)

@login_required
@require_POST
def delete_comment(request, pk):
    comment = get_object_or_404(Comments, pk=pk)

    is_comment_owner = comment.user == request.user
    is_post_owner = comment.post.user == request.user

    if is_comment_owner or is_post_owner:
        post_pk = comment.post.pk
        delete_comment_notification(comment)
        comment.delete()
        
        return redirect('post_detail', pk=post_pk)

    raise PermissionDenied

@login_required
def all_comments(request, pk):
    post = get_object_or_404(Posts, pk=pk)

    all_comments = Comments.objects.filter(post=post).order_by("-comment_time")

    return render(request,"all_comments.html",{"post": post,"all_comments": all_comments})

    # ye like wala hai  section hai 



@login_required
@require_POST
def toggle_like(request, pk):
    post = get_object_or_404(Posts, pk=pk)

    like = Like.objects.filter(
        user=request.user,
        post=post
    )

    if like.exists():
        # Unlike
        like.delete()

        Notification.objects.filter(
            sender=request.user,
            recipient=post.user,
            category="like",
            post=post
        ).delete()

    else:
        # Like
        Like.objects.create(
            user=request.user,
            post=post
        )

        # Notify the post owner, but not when liking own post
        if post.user != request.user:
            Notification.objects.create(
                sender=request.user,
                recipient=post.user,
                category="like",
                post=post
            )

    # Return to profile if the Like button was clicked there
    if request.POST.get("next") == "profile":
        return redirect("profile_view")

    # Otherwise, return to the post detail page
    return redirect("post_detail", pk=post.pk)


    






        

