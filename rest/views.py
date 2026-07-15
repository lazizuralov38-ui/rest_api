from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Category, Master, Order
from .serializers import CategorySerializer, MasterSerializer, OrderSerializer

# 1. Kategoriyalar APIsi
@api_view(['GET', 'POST'])
def category_list(request):
    if request.method == 'POST':
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    # GET so'rovi (barcha ma'lumotlarni olish)
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)
    return Response(serializer.data)


# 2. Ustalar APIsi
@api_view(['GET', 'POST'])
def master_list(request):
    if request.method == 'POST':
        serializer = MasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    masters = Master.objects.all()
    serializer = MasterSerializer(masters, many=True)
    return Response(serializer.data)


# 3. Buyurtmalar APIsi
@api_view(['GET', 'POST'])
def order_list(request):
    if request.method == 'POST':
        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
    orders = Order.objects.all()
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)
