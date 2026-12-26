from rest_framework import serializers
from .models import Category, Expense

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]
        
class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = ["id", "title", "amount", "category", "date", "note"]
        
    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError(f"Added amount must be more than 0.")
        return value 
    
    def validate_category(self, value):
        if value.user != self.context["request"].user:
            raise serializers.ValidationError(f"Verify your category.")
        return value