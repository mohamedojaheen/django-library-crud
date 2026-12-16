from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Author, Book


class CatalogueTests(TestCase):
    def setUp(self):
        self.author = Author.objects.create(name="Mary Shelley", birth_year=1797)
        self.book = Book.objects.create(title="Frankenstein", price="12.50", author=self.author)

    def test_home_lists_books(self):
        self.assertContains(self.client.get(reverse("home")), "Frankenstein")

    def test_book_detail(self):
        response = self.client.get(reverse("book_detail", args=[self.book.pk]))
        self.assertContains(response, "Mary Shelley")

    def test_add_book(self):
        data = {"title": "The Last Man", "author": self.author.pk, "price": "9.00"}
        self.assertRedirects(self.client.post(reverse("add_book"), data), reverse("home"))
        self.assertTrue(Book.objects.filter(title="The Last Man").exists())


class ReauthenticationTests(TestCase):
    def setUp(self):
        User.objects.create_user("staff", password="test-only-password", is_staff=True)
        self.login = {"username": "staff", "password": "test-only-password"}

    def test_add_author_requires_reauthentication(self):
        response = self.client.get(reverse("add_author"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("reauthenticate"), response.url)

    def test_sign_in_page_opens_directly(self):
        self.assertEqual(self.client.get(reverse("reauthenticate")).status_code, 200)

    def test_external_redirect_is_refused(self):
        data = {**self.login, "next": "https://example.org/phish"}
        response = self.client.post(reverse("reauthenticate"), data)
        self.assertEqual(response.url, "/")

    def test_one_reauthentication_per_author(self):
        self.client.post(reverse("reauthenticate"), self.login)
        self.client.post(reverse("add_author"), {"name": "Jules Verne", "birth_year": 1828})
        self.assertTrue(Author.objects.filter(name="Jules Verne").exists())
        self.assertEqual(self.client.get(reverse("add_author")).status_code, 302)
