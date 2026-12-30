 
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from .serializers import RegisterSerializer
 
 
@api_view(['GET'])
def home(request):
    return Response({
        'message': 'Welcome to My Secret Manager API!',
        'status': 'Success'
    })
 
 
@api_view(['POST'])
def register(request):
 
    serializer = RegisterSerializer(data=request.data)
 
    if serializer.is_valid():
        user = serializer.save()
 
        return Response({
            'message': 'User registered successfully!',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email
            }
        }, status=status.HTTP_201_CREATED)
 
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['POST'])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user= authenticate(
        username=username,
        password=password
    )

    if user is not None:

        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'message': 'Login successful!',
            'token': token.key,
            'username': user.username
        })

    return Response({
        'message': 'Invalid username or password.'
    }, status=status.HTTP_401_UNAUTHORIZED)