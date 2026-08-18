from django import forms

from .models import Note, Category


class NoteForm(forms.ModelForm):

    class Meta:
        model = Note

        fields = [
            "title",
            "text",
            "category",
        ]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Название заметки"
                }
            ),

            "text": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 8,
                    "placeholder": "Текст заметки"
                }
            ),

            "category": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.user = user

        self.fields["category"].queryset = Category.objects.filter(
            user=user
        )

        self.fields["category"].required = False

    def clean_title(self):
        title = self.cleaned_data["title"].strip()

        if len(title) < 3:
            raise forms.ValidationError(
                "Название должно содержать минимум 3 символа."
            )

        return title

    def clean_text(self):
        text = self.cleaned_data["text"].strip()

        if len(text) < 5:
            raise forms.ValidationError(
                "Текст заметки должен содержать минимум 5 символов."
            )

        return text

    def clean_category(self):
        category = self.cleaned_data.get("category")

        if category and category.user != self.user:
            raise forms.ValidationError(
                "Вы не можете использовать чужую категорию."
            )

        return category


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category

        fields = ["name"]

        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Например: Учёба"
                }
            )
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.user = user

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if len(name) < 2:
            raise forms.ValidationError(
                "Название категории должно содержать минимум 2 символа."
            )

        exists = Category.objects.filter(
            user=self.user,
            name__iexact=name
        ).exclude(
            pk=self.instance.pk
        ).exists()

        if exists:
            raise forms.ValidationError(
                "У вас уже есть такая категория."
            )

        return name