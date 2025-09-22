from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book, AppUser
from .serializers import BookSerializer, AppUserSerializer

class BookListCreateAPIView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
        response['from_list'] = 'list'
        return response
    
class AddNumberAPI(APIView):
    def post(self, request):
        input_value = request.data.get("value")
        input_value_2 = request.data.get("value_2")
 
        try:
            number = int(input_value)
            number_2 = int(input_value_2)
        except (TypeError, ValueError):
            return Response({"error":"Invalid input"}, status=status.HTTP_400_BAD_REQUEST)
        
        result = (number*number) + 2*(number*number_2) +(number_2*number_2)

        return Response({"input": number,"input_2":number_2,"result": result})

class RegisterAPIView(APIView):
    def post(self, request):
        serializer = AppUserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User created"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class LoginAPIView(APIView):
    def post(self, request):
        user_id = request.data.get('user_id')
        password = request.data.get('password')
        try:
            user = AppUser.objects.get(user_id=user_id, password=password)
            return Response({
                "user_id": user.user_id,
                "name": user.name,
                "designation": user.designation
            })
        except AppUser.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)