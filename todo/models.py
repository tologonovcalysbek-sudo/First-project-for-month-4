from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    # Обязательное текстовое поле для заголовка (макс. 200 символов)
    title = models.CharField(max_length=200)
    
    # Необязательное поле для описания (может быть пустым в базе и в форме)
    description = models.TextField(blank=True, null=True)
    
    # Статус выполнения, по умолчанию — Не выполнено
    completed = models.BooleanField(default=False)
    
    # Автоматическая дата создания при добавлении записи
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Связь с пользователем. При удалении пользователя удаляются и его задачи
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
    