from django.shortcuts import render
from rest_framework.decorators import APIView, api_view
from rest_framework.response import Response
from .serializers import  UserSerializer,User,RideSerializer,LoginSerializer
from django.contrib.auth import authenticate,login
from .models import Ride
from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import AllowAny



@api_view(['GET'])
def first(request):
    return Response("Hello, World!")


class register(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
class UserView(APIView):
    def get(self, request):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)
    
class LoginView(APIView):
 permission_classes = [AllowAny]
 def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']

            user = authenticate(username=username, password=password)

            if user:
                login(request, user)
                return Response({"message": "Login successful"})

            return Response({"message": "Invalid credentials"}, status=401)

        return Response(serializer.errors, status=400)
    
class RideAdd(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        data = request.data.copy()
        data['rider'] = request.user.id 
        serializer = RideSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response({'errors': serializer.errors}, status=400)


class RidesAll(APIView):
    def get(self,request):
        rides=Ride.objects.all()
        serializer=RideSerializer(rides,many=True)
        return Response(serializer.data)
    
class AvailableRides(APIView):
    def get(self,request):
        rides=Ride.objects.filter(driver__isnull=True,status='requested')
        serializer=RideSerializer(rides,many=True)
        return Response(serializer.data)
    

class updateRide(APIView):
    permission_classes = [IsAuthenticated]
    def put(self, request, ride_id):

        try:
            ride = Ride.objects.get(id=ride_id)
        except Ride.DoesNotExist:
            return Response({'message': 'Ride not found'}, status=404)

        status = request.data.get("status")

        # If ride is being accepted
        if status == "accepted":
            if ride.driver is not None:
                return Response({'message': 'Ride already accepted'}, status=400)

            if ride.rider == request.user:
                return Response({'message': 'Rider cannot accept own ride'}, status=400)

            ride.driver = request.user
            ride.status = "accepted"

        else:
            # Update other statuses
            ride.status = status

        ride.save()

        return Response({
            "message": f"Ride {ride.id} updated",
            "status": ride.status
        })
    

class UpdateLocation(APIView):
    permission_classes = [IsAuthenticated]

    def put(self,request,ride_id):

        try:
            ride = Ride.objects.get(id=ride_id)
        except Ride.DoesNotExist:
            return Response({"message":"Ride not found"},status=404)

        location = request.data.get("current_location")

        ride.current_location = location
        ride.save()

        return Response({
            "message":"Location updated",
            "current_location":ride.current_location
        })


    


