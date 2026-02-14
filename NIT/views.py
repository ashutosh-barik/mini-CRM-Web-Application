from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import Student


def home(request):
    return render(request, 'home.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Get user by username
        user = Student.objects.filter(username=username).first()

        # Check if user exists and password matches
        if user and check_password(password, user.password):
            return render(request, 'home.html')  # or redirect to dashboard
        else:
            messages.error(request, "Invalid username or password.")
            return render(request, 'login.html', {'username': username})

    return render(request, 'login.html')


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        age = request.POST.get('age')
        dob = request.POST.get('dob')
        password = request.POST.get('password')

        # Check if email already exists
        if Student.objects.filter(email=email).exists():
            messages.error(request, "This email is already registered.")
            return render(request, 'signup.html', {
                'username': username,
                'email': email,
                'age': age,
                'dob': dob
            })

        # Hash the password before saving
        hashed_password = make_password(password)

        # Create the new student
        Student.objects.create(
            username=username,
            email=email,
            age=age,
            dob=dob,
            password=hashed_password
        )

        messages.success(request, "Account created successfully! Please login.")
        return redirect('login')

    return render(request, 'signup.html')
