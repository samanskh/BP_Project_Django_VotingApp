from io import StringIO

from django.core.management import call_command
from django.test import Client, TestCase
from django.urls import reverse

from .models import Movie, Series


class VotingTests(TestCase):
    def setUp(self):
        self.movie = Movie.objects.create(name='Midnight Atlas', cover_image='movie_covers/atlas.jpg')
        self.series = Series.objects.create(name='Harbor Files')
        self.results = reverse('ratings')

    def test_catalogs_render_with_and_without_covers(self):
        response = self.client.get(reverse('movies'))
        self.assertContains(response, 'src="/media/movie_covers/atlas.jpg"')
        self.assertContains(response, reverse('vote', args=[self.movie.pk]))
        response = self.client.get(reverse('series'))
        self.assertContains(response, 'Harbor Files')
        self.assertNotContains(response, '<img')

    def test_get_does_not_record_votes(self):
        for route, title in [('vote', self.movie), ('vote_series', self.series)]:
            with self.subTest(route=route):
                response = self.client.get(reverse(route, args=[title.pk]))
                self.assertEqual(response.status_code, 405)
                title.refresh_from_db()
                self.assertEqual(title.points, 0)

    def test_movie_and_series_votes_redirect_to_results(self):
        for route, title in [('vote', self.movie), ('vote_series', self.series)]:
            with self.subTest(route=route):
                response = self.client.post(reverse(route, args=[title.pk]), follow=True)
                self.assertRedirects(response, self.results)
                self.assertContains(response, 'Vote recorded.')
                self.client.get(self.results)
                title.refresh_from_db()
                self.assertEqual(title.points, 1)

    def test_vote_requires_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        client.get(reverse('movies'))
        url = reverse('vote', args=[self.movie.pk])
        self.assertEqual(client.post(url).status_code, 403)
        self.movie.refresh_from_db()
        self.assertEqual(self.movie.points, 0)

        token = client.cookies['csrftoken'].value
        self.assertRedirects(client.post(url, {'csrfmiddlewaretoken': token}), self.results)
        self.movie.refresh_from_db()
        self.assertEqual(self.movie.points, 1)

    def test_vote_for_missing_title_returns_404(self):
        response = self.client.post(reverse('vote', args=[self.movie.pk + 1]))
        self.assertEqual(response.status_code, 404)

    def test_results_rank_by_votes_with_name_as_tiebreaker(self):
        leader = Movie.objects.create(name='Overnight Signal', points=4)
        other = Movie.objects.create(name='Borrowed Time')
        series_leader = Series.objects.create(name='The Last Relay', points=2)

        response = self.client.get(self.results)
        self.assertEqual(list(response.context['movies']), [leader, other, self.movie])
        self.assertEqual(list(response.context['series']), [series_leader, self.series])

    def test_seed_demo_preserves_existing_totals(self):
        self.movie.points = 5
        self.movie.save(update_fields=['points'])

        output = StringIO()
        call_command('seed_demo', stdout=output)
        call_command('seed_demo', stdout=output)

        self.assertEqual(Movie.objects.count(), 2)
        self.assertEqual(Series.objects.count(), 2)
        self.assertIn('Added 0 demo titles.', output.getvalue())
        self.movie.refresh_from_db()
        self.assertEqual(self.movie.points, 5)
