import pytest
from rest_framework.test import APIClient
from django.urls import reverse
from accounts.models import User

@pytest.mark.django_db
def test_create_expense_success():
    user = User.objects.create_user(email="user@test.com", name="User", password="pass123")
    client = APIClient()
    client.force_authenticate(user=user)

    url = reverse("expense-list-create")
    data = {"amount": 100, "category": "Food", "description": "Lunch", "date": "2025-08-21"}
    response = client.post(url, data, format="json")

    assert response.status_code == 201
    assert response.data["amount"] == "100.00"
    assert response.data["category"] == "Food"

@pytest.mark.django_db
def test_create_expense_invalid_amount():
    user = User.objects.create_user(email="user@test.com", name="User", password="pass123")
    client = APIClient()
    client.force_authenticate(user=user)

    url = reverse("expense-list-create")
    data = {"amount": -10, "category": "Food", "description": "Invalid", "date": "2025-08-21"}
    response = client.post(url, data, format="json")

    assert response.status_code == 400
    assert "Amount must be greater than 0" in str(response.data)
