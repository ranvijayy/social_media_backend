from django.shortcuts import render,redirect,get_object_or_404
from django.views.decorators.http import require_POST
from .forms import usercreate,userchange,editProfile
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profiles
from posts.models import Posts
from interactions.models import Like
from social.models import Follow

def register_view(request):
    if request.method == 'POST':
        form = usercreate(request.POST)
        if form.is_valid():
            user = form.save()           
            login(request,user)
            messages.success(request,"welcome to Clink")
            return redirect("profile_view")
    else:
        form = usercreate()
        
    return render(request, 'register.html',{"form":form})
    

def login_view(request):
    if request.method == 'POST':
       username = request.POST.get('username')
       password = request.POST.get('password')

       user = authenticate(request, username=username, password=password)
       if user is not None:
           login(request,user)
           messages.success(request,'loged in succesfull')
           return redirect("profile_view")

       else:
           messages.error(request,"invalid credentials")
    
    
    return render(request,'login.html')

@login_required
@require_POST
def logout_view(request):
    logout(request)
    return redirect("login_view")


@login_required
def delete_user_view(request):
    if request.method == "POST":
        current_user = request.user
        current_user.delete()
        return redirect("login_view")

    return render(request,"confirm_delete.html")



@login_required
def edit_username(request):
    current_user = request.user

    if request.method == "POST":
        form = userchange(request.POST,instance=current_user)
        if form.is_valid():
            form.save()
            messages.success(request,"username is changed")
            return redirect("profile_view")
    else:
        form = userchange(instance=current_user)

    return render(request,'profile.html',{"form":form})


@login_required
def profile_view(request):
    username = request.GET.get("username")

    if username:
        profile = get_object_or_404(
            Profiles,
            user__username=username
        )
    else:
        profile = get_object_or_404(
            Profiles,
            user=request.user
        )

    profile_user = profile.user

    posts = Posts.objects.filter(
        user=profile_user
    ).order_by("-created_at")

    liked_post_ids = Like.objects.filter(
        user=request.user,
        post__in=posts
    ).values_list("post_id", flat=True)

    is_own_profile = profile_user == request.user

    is_following = Follow.objects.filter(
        follower=request.user,
        following=profile_user
    ).exists()

    followers_count = Follow.objects.filter(
        following=profile_user
    ).count()

    following_count = Follow.objects.filter(
        follower=profile_user
    ).count()

    context = {
        "profile": profile,
        "profile_user": profile_user,
        "posts": posts,
        "posts_count": posts.count(),
        "liked_post_ids": liked_post_ids,
        "is_own_profile": is_own_profile,
        "is_following": is_following,
        "followers_count": followers_count,
        "following_count": following_count,
    }

    return render(request, "profile.html", context)

@login_required
def profile_edit(request):
    profile = get_object_or_404(Profiles, user=request.user)
    if request.method == 'POST':
        form = editProfile(request.POST,request.FILES,instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request,"updated succesfully")
            return redirect("profile_view")

    else:
        form = editProfile(instance=profile)

    return render(request, 'profile_edit.html',{"form":form})

   

