from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Username

def signup_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'accounts/signup.html', {'error': 'Passwords do not match'})

        if Username.objects.filter(name=name).exists():
            return render(request, 'accounts/signup.html', {'error': 'Username already exists'})

        user = Username(name=name, email=email)
        user.set_password(password)
        user.save()
        messages.success(request, 'Signup successful. Please log in.')
        return redirect('login')

    return render(request, 'accounts/signup.html')

def login_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        password = request.POST.get('password')

        try:
            user = Username.objects.get(name=name)
            if user.check_password(password):
                request.session['user_id'] = user.id  # Simple session management
                return redirect('welcome')
            else:
                error = "Invalid password"
        except Username.DoesNotExist:
            error = "User not found"

        return render(request, 'accounts/login.html', {'error': error})

    return render(request, 'accounts/login.html')

def welcome_view(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = Username.objects.get(id=user_id)
    return render(request, 'accounts/welcome.html', {'user': user})

def home_view(request):
    return render(request, 'accounts/home.html')
