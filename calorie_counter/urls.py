from django.urls import path
from . import views

app_name = 'calorie_counter'

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("profile/", views.profile_form, name="profile_form"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("add-entry/", views.add_calorie_entry, name="add_entry"),
    path("update-entry/<int:pk>/", views.update_calorie_entry, name="update_entry"),
    path("delete-entry/<int:pk>/", views.delete_calorie_entry, name="delete_entry"),
]
