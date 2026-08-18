from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.contrib.auth.forms import UserCreationForm
from .models import Note, Category
from .forms import NoteForm, CategoryForm


class NoteListView(LoginRequiredMixin, ListView):
    model = Note
    template_name = "notes/note_list.html"
    context_object_name = "notes"
    paginate_by = 6

    def get_queryset(self):
        queryset = Note.objects.filter(
            user=self.request.user
        ).select_related("category")

        search = self.request.GET.get("q", "").strip()

        if search:
            queryset = queryset.filter(
                title__icontains=search
            )

        category = self.request.GET.get("category")

        if category:
            queryset = queryset.filter(
                category_id=category,
                category__user=self.request.user
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["categories"] = Category.objects.filter(
            user=self.request.user
        )

        context["query"] = self.request.GET.get(
            "q",
            ""
        )

        context["selected_category"] = self.request.GET.get(
            "category",
            ""
        )

        return context


class NoteDetailView(LoginRequiredMixin, DetailView):
    model = Note
    template_name = "notes/note_detail.html"
    context_object_name = "note"

    def get_queryset(self):
        return Note.objects.filter(
            user=self.request.user
        )


class NoteCreateView(LoginRequiredMixin, CreateView):
    model = Note
    form_class = NoteForm
    template_name = "notes/note_form.html"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()

        kwargs["user"] = self.request.user

        return kwargs

    def form_valid(self, form):
        form.instance.user = self.request.user

        messages.success(
            self.request,
            "Заметка успешно создана!"
        )

        return super().form_valid(form)


class NoteUpdateView(LoginRequiredMixin, UpdateView):
    model = Note
    form_class = NoteForm
    template_name = "notes/note_form.html"

    def get_queryset(self):
        return Note.objects.filter(
            user=self.request.user
        )

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()

        kwargs["user"] = self.request.user

        return kwargs

    def form_valid(self, form):
        messages.success(
            self.request,
            "Заметка успешно изменена!"
        )

        return super().form_valid(form)


class NoteDeleteView(LoginRequiredMixin, DeleteView):
    model = Note
    template_name = "notes/note_confirm_delete.html"
    success_url = reverse_lazy("note_list")

    def get_queryset(self):
        return Note.objects.filter(
            user=self.request.user
        )

    def form_valid(self, form):
        messages.success(
            self.request,
            "Заметка удалена!"
        )

        return super().form_valid(form)


class CategoryListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = "notes/category_list.html"
    context_object_name = "categories"

    def get_queryset(self):
        return Category.objects.filter(
            user=self.request.user
        ).prefetch_related("notes")


class CategoryCreateView(LoginRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = "notes/category_form.html"
    success_url = reverse_lazy("category_list")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()

        kwargs["user"] = self.request.user

        return kwargs
    def form_valid(self, form):
        form.instance.user = self.request.user

        messages.success(
            self.request,
            "Категория создана!"
        )

        return super().form_valid(form)


class CategoryDeleteView(LoginRequiredMixin, DeleteView):
    model = Category
    template_name = "notes/category_confirm_delete.html"
    success_url = reverse_lazy("category_list")

    def get_queryset(self):
        return Category.objects.filter(
            user=self.request.user
        )

    def form_valid(self, form):
        messages.success(
            self.request,
            "Категория удалена!"
        )

        return super().form_valid(form)


class RegisterView(CreateView):
    model = User
    template_name = "registration/register.html"
    fields = [
        "username",
        "password",
    ]

    def get_form_class(self):
        return UserCreationForm

    def form_valid(self, form):
        response = super().form_valid(form)

        login(
            self.request,
            self.object
        )

        return response

    def get_success_url(self):
        return reverse_lazy("note_list")


class UserLoginView(LoginView):
    template_name = "registration/login.html"

    redirect_authenticated_user = True


class UserLogoutView(LogoutView):
    next_page = reverse_lazy("login")