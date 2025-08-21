import pytest
from rest_framework.test import APIClient
from django.urls import reverse
from accounts.models import User

@pytest.mark.django_db
def test_register_user_success():
    client = APIClient()
    url = reverse("register")
    data = {"email": "test@example.com", "name": "Test", "password": "password123"}
    response = client.post(url, data, format="json")
    assert response.status_code == 201
    assert response.data["email"] == "test@example.com"
    assert User.objects.filter(email="test@example.com").exists()

@pytest.mark.django_db
def test_register_user_duplicate_email():
    User.objects.create_user(email="test@example.com", name="Test", password="pass123")
    client = APIClient()
    url = reverse("register")
    data = {"email": "test@example.com", "name": "Another", "password": "password123"}
    response = client.post(url, data, format="json")
    assert response.status_code == 400
