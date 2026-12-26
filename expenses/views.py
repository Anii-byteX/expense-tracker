from django.shortcuts import render
from rest_framework import filters, serializers, viewsets
from .serializers import CategorySerializer, ExpenseSerializer
from rest_framework.permissions import IsAuthenticated
from .models import Category, Expense
from django.db.models import ProtectedError, Sum
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError


# Create your views here.
class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError:
            raise ValidationError(f"Delete this category's expenses first.")
        
class ExpenseViewSet(viewsets.ModelViewSet):
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ["title", "note"]
    
    def get_queryset(self):
        data = Expense.objects.filter(user=self.request.user).order_by("-date")
        params = self.request.query_params

        if params.get("category"):
            number = serializers.IntegerField().run_validation(params["category"])
            data = data.filter(category_id=number)

        if params.get("start"):
            start = serializers.DateField().run_validation(params["start"])
            data = data.filter(date__gte=start)

        if params.get("end"):
            end = serializers.DateField().run_validation(params["end"])
            data = data.filter(date__lte=end)

        return data
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
        
    @action(detail= False)
    def summary(self, request):
        data = self.filter_queryset(self.get_queryset())
        total = data.aggregate(total=Sum("amount"))["total"] or 0
        by_category = (
            data.values("category__name").annotate(total=Sum("amount")).order_by("category__name")
        )
        return Response({"total": total, "by_category": by_category})