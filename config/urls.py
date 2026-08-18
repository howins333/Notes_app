"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView

from notes.views import (
    NoteListView,
    NoteDetailView,
    NoteCreateView,
    NoteUpdateView,
    NoteDeleteView,
    CategoryListView,
    CategoryCreateView,
    CategoryDeleteView,
    RegisterView,
    UserLoginView,
    UserLogoutView,
)


urlpatterns = [

    path("admin/", admin.site.urls),
    path("", RedirectView.as_view(pattern_name="note_list", permanent=False)),
    path("register/", RegisterView.as_view(),name="register"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    path("notes/", NoteListView.as_view(), name="note_list"),
    path("notes/create/", NoteCreateView.as_view(), name="note_create"),
    path("notes/<int:pk>/", NoteDetailView.as_view(), name="note_detail"),
    path("notes/<int:pk>/update/", NoteUpdateView.as_view(), name="note_update"),
    path("notes/<int:pk>/delete/", NoteDeleteView.as_view(), name="note_delete"),
    path("categories/", CategoryListView.as_view(), name="category_list"),
    path("categories/create/", CategoryCreateView.as_view(), name="category_create"),
    path("categories/<int:pk>/delete/", CategoryDeleteView.as_view(), name="category_delete"),
]