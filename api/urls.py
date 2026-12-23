from django.urls import path

from . import views

urlpatterns = [
    path("auth/register/", views.RegisterView.as_view()),
    path("auth/login/", views.LoginView.as_view()),
    path("kb/query/", views.KBQueryView.as_view()),
    path("admin/usage-summary/", views.UsageSummaryView.as_view()),
]
