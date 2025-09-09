from django.urls import path
from . import views

# accounts urls
urlpatterns = [
    path('', views.home_view, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('welcome/',views.welcome_view, name='welcome'),
]

