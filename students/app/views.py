from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from rest_framework.permissions import IsAuthenticated

from rest_framework_simplejwt.authentication import JWTAuthentication

from .models import Student 

from .serializers import StudentSerializer

# Create your views here.


class StudentListCreateView(ListCreateAPIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsAuthenticated]

    queryset = Student.objects.filter(active_status=True)

    serializer_class = StudentSerializer

    http_method_names = ['get', 'post']


class StudentRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsAuthenticated]

    lookup_field = 'id'

    queryset = Student.objects.filter(active_status=True)

    serializer_class = StudentSerializer

    http_method_names = ['get', 'patch', 'delete']


    def perform_destroy(self, instance): 

        instance.active_status = False
        
        instance.save() 

