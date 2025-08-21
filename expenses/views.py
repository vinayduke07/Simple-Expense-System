from rest_framework import generics, permissions
from .models import Expense
from .serializers import ExpenseSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum
from django.db.models.functions import TruncMonth



"""
Using the class based views............................................
Provide more flexibility and reusability compared to function-based views.
Built on top of Python classes; support inheritance and mixins.
.......................................................................
"""

class ExpenseListCreateView(generics.ListCreateAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        queryset = Expense.objects.filter(user=user)

        start_date = self.request.query_params.get("startDate")
        end_date = self.request.query_params.get("endDate")
        category = self.request.query_params.get("category")
        sort_by = self.request.query_params.get("sortBy")  
        order = self.request.query_params.get("order", "asc")  

        # Finding the queryset with respect to range ..................
        if start_date and end_date:
            queryset = queryset.filter(date__range=[start_date, end_date])
        
        # Finding the Category queryset with the category...............
        if category:
            queryset = queryset.filter(category__iexact=category)
        
        # sort by ascending and descending orders........................
        if sort_by in ["date", "amount"]:
            if order == "desc":
                queryset = queryset.order_by(f"-{sort_by}")
            else:
                queryset = queryset.order_by(sort_by)

        return queryset


    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ExpenseDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ExpenseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Restrict to current user's expenses only.....................
        return Expense.objects.filter(user=self.request.user)


# calculating the summary for per user......
class MonthlySummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        expenses = (Expense.objects.filter(user=user).annotate(month=TruncMonth("date")).values("month", "category").annotate(total=Sum("amount")).order_by("month", "category"))

        summary = {}
        for item in expenses:
            month = item["month"].strftime("%Y-%m-%d")
            category = item["category"]
            total = float(item["total"]) 
            summary.setdefault(month, {})[category] = total

        return Response(summary)