from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
import re
from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_control


# Create your views here.


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
        if not re.match(pattern, email):
            messages.error(request, 'invalid email format')
            return redirect('register')

        if not re.match(r'^[A-Za-z][A-Za-z0-9_]{3,}$', username):
            messages.error(
                request, 'Username must start with a letter and be at least 4 characters long.')
            return redirect('register')

        if password != confirm_password:
            messages.error(request, 'password not matching !!!!!!!!!!')
            return redirect('register')

        if not re.fullmatch(r'\d{4,6}', password):
            messages.error(
                request, 'Password must contain only digits and be 4 to 6 characters long.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'username already exist !!!!!!!!!!')
            return redirect('register')
        user = User.objects.create_user(
            username=username, email=email, password=password)
        user.save()
        messages.success(request, 'Saved sucessfully')
        return redirect('hom')

    return render(request, 'register.html')


def hom(request):
    if request.user.is_authenticated:
        return redirect('main')

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('main')

        else:
            messages.error(request, 'invalid user')
            return redirect('hom')

    return render(request, 'home.html')


def log_out(request):
    logout(request)
    response = redirect('hom')

    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response


@login_required(login_url='hom')
@cache_control(no_cache=True, no_store=True, must_revalidate=True, max_age=0)
@never_cache
def main(request):
    return render(request, 'main.html')
