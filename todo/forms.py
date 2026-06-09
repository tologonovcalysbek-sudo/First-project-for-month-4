from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        # Выводим только заголовок и описание. Поле user привяжем в view, а completed сделаем бонусом
        fields = ['title', 'description', 'completed']