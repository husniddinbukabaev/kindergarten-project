from django.shortcuts import render, redirect, get_object_or_404
from .models import User
from django.contrib.auth import get_user_model



def users_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        email = request.POST.get('email')
        role = request.POST.get('role')

        username = email.split('@')[0]

        User.objects.create(
            username=username,
            first_name=first_name,
            email=email,
            role=role,
        )
        return redirect('users')
    
    users = User.objects.all()
    return render(request, 'users.html', {'users': users})


def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('users')

User = get_user_model()  
def user_list(request):
    users = User.objects.all()
    return render(request, 'users.html', {'users': users})