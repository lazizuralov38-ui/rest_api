from rest_framework import serializers
from .models import Category, Master, Order

# 1. Kategoriya uchun serializer
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'  # Hamma maydonlarni ko'rsatish


# 2. Usta uchun serializer
class MasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Master
        fields = '__all__'


# 3. Buyurtma uchun serializer
class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = '__all__'