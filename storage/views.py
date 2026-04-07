from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import File, SharedFile


# 🔐 SIGNUP
def signup_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})

        User.objects.create_user(username=username, password=password)
        return redirect('/login')

    return render(request, 'signup.html')


# 🔐 LOGIN
def login_view(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('/dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


# 🔐 LOGOUT
def logout_view(request):
    logout(request)
    return redirect('/login')


# 📁 DASHBOARD
@login_required
def dashboard(request):
    my_files = File.objects.filter(user=request.user)

    shared_files = SharedFile.objects.filter(
        shared_with=request.user
    ).select_related('file')

    return render(request, 'dashboard.html', {
        'my_files': my_files,
        'shared_files': shared_files
    })


# 📤 UPLOAD FILE
@login_required
def upload_file(request):
    if request.method == "POST":
        file = request.FILES['file']

        File.objects.create(
            user=request.user,
            file_name=file.name,
            file_url="temp",
            file_size=file.size
        )
        return redirect('/dashboard')

    return render(request, 'upload.html')


# 🔗 SHARE FILE (FIXED LOGIC)
@login_required
def share_file(request, file_id):
    if request.method == "POST":
        username = request.POST['username']

        try:
            receiver = User.objects.get(username=username)
            file = File.objects.get(id=file_id)

            # prevent duplicate sharing
            SharedFile.objects.get_or_create(
                file=file,
                shared_with=receiver
            )

            return redirect('/dashboard')

        except User.DoesNotExist:
            return render(request, 'share.html', {'error': 'User not found'})

    return render(request, 'share.html')