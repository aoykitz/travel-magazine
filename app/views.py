from django.shortcuts import render
from .forms import PoolForm
from django.shortcuts import render, redirect
from .forms import RegForm
from django.http import HttpRequest
from django.utils import timezone
from .forms import PoolForm
from django.shortcuts import get_object_or_404
from .models import Blog
from .models import Blog, Comment
from .forms import PoolForm, CommentForm
from datetime import datetime
from .forms import PoolForm, CommentForm, BlogForm

def about(request):
    return render(request, 'app/about.html')

def links(request):
    return render(request, 'app/links.html')

def registration(request):
    assert isinstance(request, HttpRequest)

    if request.method == "POST":
        regform = RegForm(request.POST)
        if regform.is_valid():
            reg_f = regform.save(commit=False)
            reg_f.is_staff = False
            reg_f.is_active = True
            reg_f.is_superuser = False
            reg_f.date_joined = timezone.now()
            reg_f.last_login = timezone.now()
            reg_f.save()
            return redirect('about')
    else:
        regform = RegForm()

    return render(request, 'app/registration.html', {
        'regform': regform,
        'year': timezone.now().year,
    })

def pool(request):
    rating_labels = {'1': '1 — ужасно', '2': '2 — плохо', '3': '3 — нормально',
                     '4': '4 — хорошо', '5': '5 — отлично'}
    freq_labels = {
        'often': 'Несколько раз в год',
        'yearly': 'Раз в год',
        'rarely': 'Реже раза в год',
        'never': 'Пока не путешествую',
    }
    interests_labels = {
        'countries': 'Рассказы о странах',
        'routes': 'Маршруты и советы',
        'photos': 'Фотографии',
        'tips': 'Лайфхаки для путешественников',
    }

    if request.method == 'POST':
        form = PoolForm(request.POST)
        if form.is_valid():
            data = {
                'name': form.cleaned_data['name'],
                'email': form.cleaned_data['email'],
                'rating': rating_labels.get(form.cleaned_data['rating'], form.cleaned_data['rating']),
                'travel_freq': freq_labels.get(form.cleaned_data['travel_freq'], form.cleaned_data['travel_freq']),
                'interests': ', '.join(
                    interests_labels.get(x, x) for x in form.cleaned_data['interests']
                ) or '—',
                'favorite_place': form.cleaned_data['favorite_place'] or '—',
                'message': form.cleaned_data['message'] or '—',
            }
            return render(request, 'app/pool.html', {'form': None, 'data': data})
        else:
            return render(request, 'app/pool.html', {'form': form})
    else:
        form = PoolForm()
        return render(request, 'app/pool.html', {'form': form})
    
def blog(request):
    posts = Blog.objects.all()
    return render(request, 'app/blog.html', {
        'title': 'Блог',
        'posts': posts,
        'year': datetime.now().year,
    })


def blogpost(request, parametr):
    post_1 = get_object_or_404(Blog, id=parametr)
    comments = Comment.objects.filter(post=post_1)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment_f = form.save(commit=False)
            comment_f.author = request.user
            comment_f.date = datetime.now()
            comment_f.post = post_1
            comment_f.save()
            return redirect('blogpost', parametr=post_1.id)
    else:
        form = CommentForm()

    return render(request, 'app/blogpost.html', {
        'post_1': post_1,
        'comments': comments,
        'form': form,
        'year': datetime.now().year,
    })
def newpost(request):
    if not request.user.is_superuser:
        return redirect('about')

    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog_f = form.save(commit=False)
            blog_f.author = request.user
            blog_f.save()
            return redirect('blog')
    else:
        form = BlogForm()

    return render(request, 'app/newpost.html', {'form': form})


def videopost(request):
    return render(request, 'app/videopost.html')