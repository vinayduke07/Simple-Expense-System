from django.urls import path
from .views import ExpenseListCreateView, ExpenseDetailView, MonthlySummaryView

urlpatterns = [
    path("expenses/", ExpenseListCreateView.as_view(), name="expense-list-create"),
    path("expenses/<int:pk>/", ExpenseDetailView.as_view(), name="expense-detail"),
    path("expenses/summary/monthly/", MonthlySummaryView.as_view(), name="monthly-summary"),
]
