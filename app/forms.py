from django import forms
from django.db import models
from .models import Comment, Blog

class PoolForm(forms.Form):
    name = forms.CharField(
        label='Ваше имя',
        min_length=2,
        max_length=50,
        widget=forms.TextInput(attrs={'placeholder': 'Как к вам обращаться?'})
    )
    email = forms.EmailField(
        label='E-mail',
        min_length=5,
        widget=forms.EmailInput(attrs={'placeholder': 'you@example.com'})
    )
    rating = forms.ChoiceField(
        label='Оцените наш сайт',
        choices=[(str(i), str(i)) for i in range(1, 6)],
        widget=forms.RadioSelect,
        initial='5'
    )
    travel_freq = forms.ChoiceField(
        label='Как часто вы путешествуете?',
        choices=[
            ('often', 'Несколько раз в год'),
            ('yearly', 'Раз в год'),
            ('rarely', 'Реже раза в год'),
            ('never', 'Пока не путешествую'),
        ],
        initial='yearly'
    )
    interests = forms.MultipleChoiceField(
        label='Что вам интересно на сайте?',
        choices=[
            ('countries', 'Рассказы о странах'),
            ('routes', 'Маршруты и советы'),
            ('photos', 'Фотографии'),
            ('tips', 'Лайфхаки для путешественников'),
        ],
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    favorite_place = forms.CharField(
        label='Ваше любимое место на планете',
        required=False,
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Например, Байкал или Исландия'})
    )
    message = forms.CharField(
        label='Пожелания и предложения',
        required=False,
        max_length=500,
        widget=forms.Textarea(attrs={'rows': 4, 'cols': 40, 'placeholder': 'Что бы вы хотели увидеть на сайте?'})
    )
from django.contrib.auth.forms import AuthenticationForm

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Логин',
        widget=forms.TextInput(attrs={'autofocus': True})
    )
    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput
    )
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': "Комментарий"}
        widgets = {
            'text': forms.Textarea(attrs={'rows': 4, 'cols': 60, 'placeholder': 'Ваш комментарий...'}),
        }
class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ('title', 'short_description', 'image', 'content')
        labels = {
            'title': 'Заголовок',
            'short_description': 'Краткое содержание',
            'image': 'Картинка',
            'content': 'Полное содержание',
        }
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Заголовок статьи'}),
            'short_description': forms.TextInput(attrs={'placeholder': '1–2 предложения'}),
            'content': forms.Textarea(attrs={'rows': 8, 'cols': 60}),
        }
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username',)
        labels = {'username': 'Имя пользователя'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].label = 'Имя пользователя'
        self.fields['username'].help_text = (
            'Обязательное поле. Не более 150 символов. '
            'Разрешены только буквы, цифры и символы @/./+/-/_.'
        )

        self.fields['password1'].label = 'Пароль'
        self.fields['password1'].help_text = (
            'Пароль должен содержать минимум 8 символов. '
            'Не может быть слишком простым, похожим на личные данные '
            'или состоять только из цифр.'
        )

        self.fields['password2'].label = 'Подтверждение пароля'
        self.fields['password2'].help_text = 'Введите тот же пароль ещё раз.'

        # Русские сообщения об ошибках (если что-то введено неверно)
        self.fields['username'].error_messages = {
            'required': 'Это поле обязательно.',
            'invalid': 'Введите корректное имя пользователя.',
            'unique': 'Пользователь с таким именем уже существует.',
        }
        self.fields['password2'].error_messages = {
            'password_mismatch': 'Пароли не совпадают.',
        }