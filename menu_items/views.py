
from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test

from django.core.paginator import Paginator

from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from .models import Food
from .forms import FoodForm, RegisterForm


# ==========================================
# ADMIN PERMISSION
# ==========================================

admin_required = user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='login'
)


# ==========================================
# EXPLORE MENU - LOGIN REQUIRED
# ==========================================

@never_cache
@login_required(login_url='login')
def explore_menu(request):

    foods = Food.objects.all().order_by('-created_at')

    search_query = request.GET.get('search', '')
    category = request.GET.get('category', '')
    availability = request.GET.get('availability', '')
    food_type = request.GET.get('food_type', '')
    sort_by = request.GET.get('sort', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    if search_query:
        foods = foods.filter(name__icontains=search_query)

    if category:
        foods = foods.filter(category=category)

    if availability == 'available':
        foods = foods.filter(is_available=True)

    elif availability == 'unavailable':
        foods = foods.filter(is_available=False)

    if food_type:
        foods = foods.filter(food_type=food_type)

    if min_price:
        foods = foods.filter(price__gte=min_price)

    if max_price:
        foods = foods.filter(price__lte=max_price)

    if sort_by == 'price_low':
        foods = foods.order_by('price')

    elif sort_by == 'price_high':
        foods = foods.order_by('-price')

    elif sort_by == 'oldest':
        foods = foods.order_by('created_at')

    else:
        foods = foods.order_by('-created_at')

    paginator = Paginator(foods, 3)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Food.objects.values_list(
        'category', flat=True
    ).distinct()

    return render(request, 'explore_menu.html', {
        'foods': page_obj,
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category,
        'availability': availability,
        'food_type': food_type,
        'sort_by': sort_by,
        'min_price': min_price,
        'max_price': max_price,
    })


# ==========================================
# HOME PAGE - LOGIN REQUIRED
# ==========================================

@never_cache
@login_required(login_url='login')
def food_home(request):

    foods = Food.objects.all().order_by('-created_at')

    search_query = request.GET.get('search', '')
    category = request.GET.get('category', '')
    availability = request.GET.get('availability', '')
    sort_by = request.GET.get('sort', '')
    food_type = request.GET.get('food_type', '')

    if search_query:
        foods = foods.filter(name__icontains=search_query)

    if category:
        foods = foods.filter(category=category)

    if availability == 'available':
        foods = foods.filter(is_available=True)

    elif availability == 'unavailable':
        foods = foods.filter(is_available=False)

    if food_type:
        foods = foods.filter(food_type=food_type)

    if sort_by == 'price_low':
        foods = foods.order_by('price')

    elif sort_by == 'price_high':
        foods = foods.order_by('-price')

    elif sort_by == 'oldest':
        foods = foods.order_by('created_at')

    else:
        foods = foods.order_by('-created_at')

    categories = Food.objects.values_list(
        'category', flat=True
    ).distinct()

    paginator = Paginator(foods, 3)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'food_home.html', {
        'foods': page_obj,
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category,
        'availability': availability,
        'sort_by': sort_by,
        'food_type': food_type,
    })


# ==========================================
# ADD FOOD - ADMIN ONLY
# ==========================================

@never_cache
@admin_required
def add_food(request):

    if request.method == 'POST':

        form = FoodForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('food_home')

    else:
        form = FoodForm()

    return render(request, 'add_food.html', {
        'form': form
    })


# ==========================================
# FOOD DETAILS - LOGIN REQUIRED
# ==========================================

@never_cache
@login_required(login_url='login')
def food_detail(request, id):

    food = get_object_or_404(Food, id=id)

    return render(request, 'onefood_detail.html', {
        'food': food
    })


# ==========================================
# EDIT FOOD - ADMIN ONLY
# ==========================================

@never_cache
@admin_required
def edit_food(request, id):

    food = get_object_or_404(Food, id=id)

    if request.method == 'POST':

        form = FoodForm(
            request.POST,
            request.FILES,
            instance=food
        )

        if form.is_valid():
            form.save()
            return redirect('food_home')

    else:
        form = FoodForm(instance=food)

    return render(request, 'edit_food.html', {
        'form': form,
        'food': food
    })


# ==========================================
# DELETE FOOD - ADMIN ONLY
# ==========================================

@never_cache
@admin_required
def delete_food(request, id):

    food = get_object_or_404(Food, id=id)

    if request.method == 'POST':
        food.delete()
        return redirect('food_home')

    return render(request, 'delete_food.html', {
        'food': food
    })


# ==========================================
# DASHBOARD - ADMIN ONLY
# ==========================================

@never_cache
@admin_required
def dashboard(request):

    total_foods = Food.objects.count()

    available_foods = Food.objects.filter(
        is_available=True
    ).count()

    unavailable_foods = Food.objects.filter(
        is_available=False
    ).count()

    total_categories = Food.objects.values(
        'category'
    ).distinct().count()

    category_data = []

    categories = Food.objects.values_list(
        'category', flat=True
    ).distinct()

    for category in categories:

        count = Food.objects.filter(
            category=category
        ).count()

        category_data.append({
            'name': category,
            'count': count
        })

    return render(request, 'dashboard.html', {
        'total_foods': total_foods,
        'available_foods': available_foods,
        'unavailable_foods': unavailable_foods,
        'total_categories': total_categories,
        'category_data': category_data,
    })


# ==========================================
# USER REGISTRATION
# ==========================================

def register_user(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Registration successful! Please login.'
            )

            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {
        'form': form
    })


# ==========================================
# USER LOGIN
# ==========================================

def login_user(request):

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            messages.success(
                request,
                'Login successful!'
            )

            return redirect('food_home')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {
        'form': form
    })


# ==========================================
# USER LOGOUT
# ==========================================

@require_POST
def logout_user(request):

    logout(request)

    messages.success(
        request,
        'You have been logged out successfully.'
    )

    return redirect('login')
