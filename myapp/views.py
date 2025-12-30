from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

from .models import Accommodation, Package, Tour, Booking


def home(request):
    packages = Package.objects.filter(is_active=True)
    return render(request, 'home.html', {'packages': packages})


def packages_list(request):
    packages = Package.objects.filter(is_active=True)
    return render(request, 'packages.html', {'packages': packages})


# ================= REGISTER =================
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password1')
        confirm_password = request.POST.get('password2')

        if not username or not password or not confirm_password:
            messages.error(request, 'All fields are required')
            return redirect('register')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, 'Registered successfully! Please login.')
        return redirect('login')

    return render(request, 'register.html')


# ================= LOGIN =================
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('login')


# ================= OTHERS =================
def package_detail(request, id):
    package = get_object_or_404(Package, id=id)
    return render(request, 'package_detail.html', {'package': package})


def booking(request, id):
    package = get_object_or_404(Package, id=id)

    if request.method == 'POST':
        Booking.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            date=request.POST.get('date'),
            guests=request.POST.get('guests'),
            package=package
        )
        return redirect('home')

    return render(request, 'booking.html', {'package': package})


def accommodation_list(request):
    accommodations = Accommodation.objects.all()
    return render(request, 'myapp/accommodations.html', {'accommodations': accommodations})


def destinations(request):
    return render(request, 'myapp/destinations.html')


def support(request):
    return render(request, 'myapp/support.html')


def category_packages(request, category):
    packages = Package.objects.filter(category=category, is_active=True)
    return render(request, 'myapp/packages_by_category.html', {
        'packages': packages,
        'category': category
    })


def india_tours(request):
    tours = Tour.objects.all()
    return render(request, 'myapp/tour_list.html', {'tours': tours})


def tour_detail(request, id):
    tour = get_object_or_404(Tour, id=id)
    return render(request, 'myapp/tour_detail.html', {'tour': tour})
