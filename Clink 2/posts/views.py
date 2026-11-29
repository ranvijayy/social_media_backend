from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import postform
from .models import Posts,Postsimage
from django.contrib import messages
from django.contrib.auth.models import User
from interactions.models import Like

@login_required
def create_post(request):
    if request.method == "POST":
        form = postform(request.POST)

        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()

            for image in request.FILES.getlist('images'):
                Postsimage.objects.create(post=post,image=image)

            return redirect("profile_view")

    else:
        form = postform()

    return render(request, "create_post.html", {"form": form})


@login_required
def delete_post(request, pk):
    post = get_object_or_404(Posts, pk=pk)

    if post.user != request.user:
        messages.error(request, "You cannot delete this post.")
        return redirect("profile_view")

    if request.method == "POST":
        post.delete()
        messages.success(request, "Post deleted successfully.")
        return redirect("profile_view")

    return render(request, "delete_post.html", {"post": post})

@login_required
def edit_post(request,pk):
    post = get_object_or_404(Posts, pk=pk)

    if post.user != request.user:
            messages.error(request, "You cannot edit this post.")
            return redirect("profile_view")

    if request.method == "POST":
        form = postform(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request,'post is updated')
            return redirect("profile_view")
    else:
        form = postform(instance=post)

    return render(request, 'post_edit.html',{"form":form})

def user_posts(request, pk):
    user = get_object_or_404(User, pk=pk)
    user_posts = Posts.objects.filter(user=user).order_by('-created_at')
    return render(request,'user_posts.html',{'profile_user': user, 'posts': user_posts})


@login_required
def post_detail(request, pk):
    post = get_object_or_404(Posts, pk=pk)

    images = Postsimage.objects.filter(post=post)
    comments = post.comments.select_related('user').order_by('-comment_time')
    likes = post.likes.all()

    user_liked = Like.objects.filter(
        user=request.user,
        post=post
    ).exists()

    context = {
        'post': post,
        'images': images,
        'comments': comments,
        'likes': likes,
        'likes_count': likes.count(),
        'comments_count': comments.count(),
        'user_liked': user_liked,
    }

    return render(request, 'post_detail.html', context)
