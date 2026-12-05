from datetime import datetime
from django.db import models
from django.urls import reverse
from django.contrib import admin
from django.contrib.auth.models import User


class Blog(models.Model):
    title = models.CharField(max_length=100, verbose_name="Заголовок")
    short_description = models.CharField(max_length=200, verbose_name="Краткое содержание")
    content = models.TextField(verbose_name="Полное содержание")
    posted = models.DateTimeField(default=datetime.now, db_index=True, verbose_name="Опубликована")
    author = models.ForeignKey(
        User, null=True, blank=True,
        on_delete=models.SET_NULL, verbose_name="Автор"
    )
    image = models.ImageField(
        upload_to='images/',
        blank=True,
        null=True,
        verbose_name="Картинка"
    )
    
    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blogpost', kwargs={'parametr': self.pk})

    class Meta:
        ordering = ['-posted']
        verbose_name = 'Статья блога'
        verbose_name_plural = 'Статьи блога'


class Comment(models.Model):
    text = models.TextField(verbose_name="Текст комментария")
    date = models.DateTimeField(default=datetime.now, verbose_name="Дата добавления")
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name="Автор"
    )
    post = models.ForeignKey(
        Blog, on_delete=models.CASCADE, verbose_name="Статья",
        related_name='comments'
    )

    def __str__(self):
        return f"Комментарий от {self.author} к «{self.post.title}»"

    class Meta:
        ordering = ['-date']
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'posted')
    list_filter = ('author', 'posted')
    search_fields = ('title', 'content')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'post', 'date')
    list_filter = ('author', 'date')
    search_fields = ('text',)