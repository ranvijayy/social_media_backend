from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.models import User
from .models import Follow
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def follow(request,pk):
    another_user = get_object_or_404(User, pk=pk)
    if request.method == "POST":
        
        if Follow.objects.filter(follower=request.user , following=another_user).exists():
           messages.error(request,"you already followed this id ")
           return redirect('profile_view', pk=another_user.pk)

        if another_user == request.user:
           messages.error(request, "You cannot follow yourself.")
           return redirect('profile_view', pk=another_user.pk)
           
        if another_user != request.user:
          Follow.objects.create(follower=request.user,following=another_user)
          messages.success(request,'followed')
          return redirect(
               f"/profile/?username={another_user.username}"
            )
          
    return redirect(
    f"/profile/?username={another_user.username}"
)
          
@login_required  
def Unfollow(request,pk):
    another_user = get_object_or_404(User, pk=pk)
    if request.method == "POST":
        
        if Follow.objects.filter(follower=request.user , following=another_user).exists():
           Follow.objects.filter(follower=request.user , following=another_user).delete()
           messages.success(request,'unfollowed')
           return redirect('profile_view', pk=another_user.pk)

        else:
            messages.error(request,"you already dont follow that user")
            return redirect(
               f"/profile/?username={another_user.username}"
            )
                        
    return redirect(
    f"/profile/?username={another_user.username}"
)
   


def followers_list(request,pk):
   current_user = get_object_or_404(User, pk=pk)
   followers = Follow.objects.filter(following=current_user).all().order_by("-created_at")
   followers_count  = followers.count()

   return render(request, 'follower_list.html',{"followers":followers, 'follower_count':followers_count})



def following_list(request,pk):
   current_user = get_object_or_404(User, pk=pk)
   following = Follow.objects.filter(follower=current_user).all().order_by("-created_at")
   following_count  = following.count()

   return render(request, 'following_list.html',{"following":following, 'following_count':following_count})


@login_required
def mutual(request,pk):
   another_user = get_object_or_404(User, pk=pk)
   current_user = request.user
   

   mutual = []

   following = Follow.objects.filter(follower=current_user).all()
   another_follower = Follow.objects.filter(following=another_user).all()

   for i in following:
      for j in another_follower:
         if i.following == j.follower:
            mutual.append(i.following)

   count = len(mutual)
            

   return render(request,'mutual_list.html',{'mutual':mutual , 'count':count})



   
