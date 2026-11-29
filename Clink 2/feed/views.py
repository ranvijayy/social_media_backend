from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Q
from posts.models import Posts
from social.models import Follow

@login_required
def feed_view(request):
    user = request.user

    following_users = Follow.objects.filter(follower=user).values_list("following_id", flat=True)

    following_posts = Posts.objects.filter(user_id__in=following_users).order_by("-created_at")

    public_posts = Posts.objects.exclude(Q(user=user) | Q(user_id__in=following_users)).order_by("-created_at")

    feed_posts = list(following_posts) + list(public_posts)

    return render(request, "feed.html", {"posts": feed_posts})





@login_required
def get_public_posts(request):
    user = request.user
    following_users = Follow.objects.filter(follower=user).values_list("following_id", flat=True)
    public_posts = Posts.objects.exclude(Q(user=user) | Q(user_id__in=following_users)).order_by("-created_at")
    return render(request, "public_feed.html", {"public_posts":public_posts})


@login_required
def following_feed(request):
    user = request.user
    following_users = Follow.objects.filter(follower=user).values_list("following_id", flat=True)
    following_posts = Posts.objects.filter(user_id__in=following_users).order_by("-created_at")
    return render(request, "feed.html", {"posts": following_posts})


@login_required
def get_feed_posts(request):
    user = request.user
    following_users = Follow.objects.filter(follower=user).values_list("following_id", flat=True)
    following_posts = Posts.objects.filter(user_id__in=following_users).order_by("-created_at")
    public_posts = Posts.objects.exclude(Q(user=user) | Q(user_id__in=following_users)).order_by("-created_at")
    return list(following_posts) + list(public_posts)


