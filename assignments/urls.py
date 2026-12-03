# Imports Django's path function
from django.urls import path

# Imports our views from views.py
from . import views
from django.contrib.auth import views as auth_views


# URLs for the assignments app
urlpatterns = [
    # The empty path sends the user to the dashboard
    path('', views.dashboard, name='dashboard'),

    # Page for adding a new assignment
    path('add/', views.add_assignment, name='add_assignment'),

    # Edits a specific assignment using its ID
    path('edit/<int:assignment_id>/', views.edit_assignment, name='edit_assignment'),

    # Deletes a specific assignment using its ID
    path('delete/<int:assignment_id>/', views.delete_assignment, name='delete_assignment'),

    # Marks a specific assignment as completed
    path(
        'complete/<int:assignment_id>/',
        views.mark_completed,
        name='mark_completed'
    ),

    # Displays completed assignments
    path(
        'completed/',
        views.completed_assignments,
        name='completed_assignments'
    ),

    path(
        'register/', views.register, name='register'
    ),

    # Displays and processes the login page
path(
    'login/',
    auth_views.LoginView.as_view(
        template_name='assignments/login.html'
    ),
    name='login'
),

# Logs the user out
path(
    'logout/',
    auth_views.LogoutView.as_view(),
    name='logout'
),

# Learned Techniques URL
path(
    'learned/',
    views.learned_techniques,
    name='learned_techniques'
),
]