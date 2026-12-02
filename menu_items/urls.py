
from django.urls import path
from . import views

urlpatterns = [

    # Home
    path('', views.food_home, name='food_home'),

    # Food Management
    path('add/', views.add_food, name='add_food'),
    path('food/<int:id>/', views.food_detail, name='food_detail'),
    path('edit/<int:id>/', views.edit_food, name='edit_food'),
    path('delete/<int:id>/', views.delete_food, name='delete_food'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Explore Menu
    path('explore-menu/', views.explore_menu, name='explore_menu'),

    # Authentication
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

]
