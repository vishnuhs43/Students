from django.contrib.auth import authenticate

from rest_framework.views import APIView

from rest_framework.response import Response

from rest_framework.permissions import AllowAny

from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import ProfileSerializer


class LoginView(APIView):

    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):

        username = request.data.get('username')

        password = request.data.get('password')

        if not username or not password:

            return Response({'error': 'Must provide username and password'}, status=400)

        user = authenticate(username=username, password=password)

        if user:

            refresh_token = RefreshToken.for_user(user)

            access_token = refresh_token.access_token

            data = {'access token': str(access_token), 'refresh token': str(refresh_token)}

            return Response(data, status=200)

        return Response({'msg': 'invalid username or password'}, status=401)


class RegisterView(APIView):

    permission_classes = [AllowAny]

    serializer_class = ProfileSerializer

    def post(self, request, *args, **kwargs):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response({'msg': 'user created successfully'}, status=201)

        return Response(serializer.errors, status=400)
