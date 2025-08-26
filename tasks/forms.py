from django import forms
from .models import Category, Task

class TaskFilterForm(forms.Form):
    search = forms.CharField(
        required=False,
        label='Поиск',
        widget=forms.TextInput(attrs={'placeholder': 'Поиск по названию'})
    )
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        label='Категория',
        empty_label='Все категории'
    )


class TaskCreateForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'desc', 'category']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Название задачи'}),
            'description': forms.Textarea(attrs={'placeholder': 'Описание задачи'}),
            'category': forms.Select(),
        }