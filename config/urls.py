from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [

    path('admin/', admin.site.urls),

    # PAGE LOGIN
    path(
        '',
        auth_views.LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),

    # APPLICATION
    path(
        'reclamations/',
        include('reclamations.urls')
    ),

    # LOGOUT
    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),
]