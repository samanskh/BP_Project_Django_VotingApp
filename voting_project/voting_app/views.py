from django.contrib import messages
from django.db.models import F
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import Movie, Series


def home(request):
    return render(request, 'home.html')


def movies(request):
    return render(request, 'catalog.html', {
        'heading': 'Movies',
        'entries': Movie.objects.order_by('name', 'pk'),
        'vote_route': 'vote',
    })


def series(request):
    return render(request, 'catalog.html', {
        'heading': 'Series',
        'entries': Series.objects.order_by('name', 'pk'),
        'vote_route': 'vote_series',
    })


def record_vote(request, entries, entry_id):
    updated = entries.filter(pk=entry_id).update(points=F('points') + 1)
    if not updated:
        raise Http404('Title not found.')
    messages.success(request, 'Vote recorded.')
    return redirect('ratings')


@require_POST
def vote(request, movie_id):
    return record_vote(request, Movie.objects, movie_id)


@require_POST
def vote_series(request, series_id):
    return record_vote(request, Series.objects, series_id)


def ratings(request):
    return render(request, 'ratings.html', {
        'movies': Movie.objects.order_by('-points', 'name', 'pk'),
        'series': Series.objects.order_by('-points', 'name', 'pk'),
    })
