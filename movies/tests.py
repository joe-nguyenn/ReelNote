from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Movie
from datetime import date   


class AuthenticationTests(TestCase):

    def test_dashboard_requires_login(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 302)
        self.assertIn('/accounts/login/', response.url)


    def setUp(self):
        self.user_1 = User.objects.create_user(
            username='user_1',
            password='test_test'
        )

        self.user_2 = User.objects.create_user(
            username='user_2',
            password='test_test'
        )

        self.movie = Movie.objects.create(
            user=self.user_1,
            title='Inception',
            date_watched=date(2026, 1, 15),
            rating=9,
            review='awesome movie'
        )



    def test_user_cannot_view_another_users_movie(self):
        self.client.login(username='user_2', password='test_test')

        url = reverse('movie_details', args=[self.movie.id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)


    def test_user_cannot_edit_another_users_movie(self):
        self.client.login(username='user_2', password='test_test')

        url = reverse('edit_movie', args=[self.movie.id])
        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)


    def test_user_cannot_delete_another_users_movie(self):
        self.client.login(username='user_2', password='test_test')

        url = reverse('delete_movie', args=[self.movie.id])
        response = self.client.post(url)

        self.assertEqual(response.status_code, 404)
        self.assertTrue(Movie.objects.filter(id=self.movie.id).exists())


    def test_user_cannot_modify_another_users_movie(self):
        self.client.login(username='user_2', password='test_test')

        url = reverse('edit_movie', args=[self.movie.id])


        response = self.client.post(url, {
            'title': '!ncept1oN',
            'date_watched': '2026-01-15',
            'rating': 1,
            'review': 'terrible movie'
        })


        self.assertEqual(response.status_code, 404)



        self.movie.refresh_from_db()
        self.assertEqual(self.movie.title, 'Inception')
        self.assertEqual(self.movie.rating, 9)



class MovieWorkflowTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='test_user',
            password='test12345'
        )

        self.client.login(username='test_user', password='test12345')



    def test_user_can_add_movie(self):
        url = reverse('add_movie')

        response = self.client.post(url, {
            'title': 'The Godfather',
            'date_watched': '2026-03-15',
            'rating': 10,
            'review': 'awesome movie'
        })

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            Movie.objects.filter(
                user=self.user,
                title='The Godfather'
            ).exists()
        )


    def test_user_can_edit_movie(self):
        movie = Movie.objects.create(
            user=self.user,
            title='The Godfather',
            date_watched=date(2026, 3, 15),
            rating=10,
            review='awesome movie'
        )

        url = reverse('edit_movie', args=[movie.id])

        response = self.client.post(url, {
            'title': 'The Godfather',
            'date_watched': '2026-03-15',
            'rating': 9,
            'review': 'still a great movie'
        })

        self.assertEqual(response.status_code, 302)



    def test_user_can_delete_movie(self):
        movie = Movie.objects.create(
            user=self.user,
            title='The Godfather',
            date_watched=date(2026, 3, 15),
            rating=10,
            review='awesome movie'
        )

        url = reverse('delete_movie', args=[movie.id])

        response = self.client.post(url)

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            Movie.objects.filter(id=movie.id).exists()
        )


    def test_invalid_rating(self):
        url = reverse('add_movie')

        response = self.client.post(url, {
            'title': 'The Godfather',
            'date_watched': '2026-03-15',
            'rating': 100,
            'review': 'awesome movie'
        })

        self.assertEqual(response.status_code, 200)

        self.assertFalse(
            Movie.objects.filter(
                user=self.user,
                title='The Godfather'
            ).exists()
        )


    def test_delete_movie_without_csrf_token(self):
        movie = Movie.objects.create(
            user=self.user,
            title='The Godfather',
            date_watched=date(2026, 3, 15),
            rating=10,
            review='awesome movie'
        )

        client = Client(enforce_csrf_checks=True)
        client.force_login(self.user)

        url = reverse('delete_movie', args=[movie.id])
        response = client.post(url)

        self.assertEqual(response.status_code, 403)
        self.assertTrue(Movie.objects.filter(id=movie.id).exists())