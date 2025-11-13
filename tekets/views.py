from django.shortcuts import render
from . models import Movie, Guest, Reservation, Post
from . serializer import MovieSerializer, GuestSerializer, ReservationSerializer ,PostSerializer
from rest_framework import viewsets, mixins, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from django.http.response import JsonResponse
from rest_framework import decorators, status
from rest_framework.decorators import api_view   
from django.http import Http404
from rest_framework import mixins, generics , viewsets
from rest_framework.authentication import BaseAuthentication, TokenAuthentication, BasicAuthentication
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAutorOrReadOnly
from . pagination import Paginationlist

# Create your views here.

#1 without rest and no model query {fbv.. function based view}
def no_rest_no_model(request):
    
    movies = [
        {
            'id': 1,
            'name': 'Inception',
           
            'year': 2010
        },
        {
            'id': 2,
            'name': 'The Matrix',
            
        },
        {
            'id': 3,
            'name': 'Interstellar',
        
            'year': 2014
        }
    ]
    return JsonResponse(movies , safe=False )

#2 model data without rest {fbv.. function based view}
def no_rest_from_model(request):
   data= Guest.objects.all()
   resbonse= {
       'guests': list(data.values('name','mobile'))
   }
   return JsonResponse(resbonse,safe=False)

#list= get
#create= post
#detail , pk (primary kay (uesd for 1 product))= get
#delete= delete
#update= put/ patch

#3 function based view with rest api and model data fbv
# get  , post
@api_view(['GET' , 'POST'])
def fbv_list(request):
   #get
   if request.method=='GET':
       guests=Guest.objects.all()
       serializer=  GuestSerializer(guests, many=True)
       return Response(serializer.data)
   #post
   elif request.method=='POST':
       serializer=GuestSerializer(data=request.data)
       if serializer.is_valid():
           serializer.save()
           return Response(serializer.data , status=status.HTTP_201_CREATED)
       else: 
           return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
##  put. delete. get
@api_view(['GET' , 'PUT' , 'DELETE'])   
def fbv_pk(request, pk):
    #get_pk
    try:
        guests=Guest.objects.get(pk=pk)
    except Guest.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)   
    if request.method=='GET':
        serializer= GuestSerializer(guests)
        return Response(serializer.data)
    #put
    elif request.method=='PUT':
        serializer=GuestSerializer(guests, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
          return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
    #delete
    elif request.method=='DELETE':
        guests.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
#4 class based view with rest api and model data cbv
# list= get , post
class cbv_list(APIView):
    #get
    def get(self, request):
        geusts=Guest.objects.all() 
        serializer=GuestSerializer(geusts, many=True)   
        return Response(serializer.data)
    #bost
    def post(self,request):
        serializer=GuestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
# detail= get , put , delete
class cbv_pk(APIView):   
    #get
    def get_object(self,  pk):
        try:
           return Guest.objects.get(pk=pk)
        except Guest.DoesNotExist:
            return None
    def get(self, request, pk):
        guests=self.get_object(pk=pk)
        serializer=GuestSerializer(guests)
        return Response(serializer.data)
    
    #put
    def put(self,request, pk):
        
        guests=self.get_object(pk=pk)
        serializer=GuestSerializer(guests,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
    #delete
    def delete(self ,request, pk ):
            Guest=self.get_object(pk=pk)
            Guest.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
 
 #5                                                                 
#6
# mixins
#mixins list        create= post,  list=get
class Mixins_list(mixins.ListModelMixin,  mixins.CreateModelMixin,generics.GenericAPIView):
    queryset=Guest.objects.all()
    serializer_class=GuestSerializer
    def get(self,request,):
        return self.list(request,)
    def post(self,request,):
        return self.create(request,)
   
#mixins_pk .. destory= delete , update=put ,   list= get .. {retrieve=  للي هتجيب ال  pk   او  id}
class Mixins_pk(mixins.UpdateModelMixin,mixins.DestroyModelMixin,mixins.RetrieveModelMixin,generics.GenericAPIView,mixins.ListModelMixin): 
     queryset=Guest.objects.all()
     serializer_class=GuestSerializer
     def get(self, request, *args, **kwargs):
         return self.retrieve(request,*args, **kwargs)
     def put(self, request, *args, **kwargs):
         return self.update(request,*args, **kwargs)
     def delete(self, request, *args, **kwargs):
         return self.destroy(request,*args, **kwargs)
  
#7  
#Generics     get .. post 
class Generics_list(generics.ListCreateAPIView):
    queryset=Guest.objects.all()
    serializer_class=GuestSerializer
    authentication_classes= [TokenAuthentication]
    # permission_classes= [IsAuthenticated]
    
    
    
#grnerics put get delete  
#generics_pk 
class Generics_pk(generics.RetrieveUpdateDestroyAPIView ):
    queryset=Guest.objects.all()
    serializer_class=GuestSerializer
    authentication_classes= [TokenAuthentication]
    permission_classes= [IsAutorOrReadOnly]
    pagination_class=Paginationlist



#8 viewsets   gests
class Viewsets_gests(viewsets.ModelViewSet):
    queryset=Guest.objects.all()
    serializer_class=GuestSerializer
    pagination_class=Paginationlist
    permission_classes= [IsAutorOrReadOnly]

    
#  viewsets  Movies
class Viewsets_Movies(viewsets.ModelViewSet):
    queryset=Movie.objects.all()
    serializer_class= MovieSerializer
   
    
#  viewsets reservation    
class Viewsets_reservation(viewsets.ModelViewSet):
    queryset=Reservation.objects.all()
    serializer_class=ReservationSerializer
    
    
#9find movies
@api_view(['GET'])
def find_movies(request):
    movies = Movie.objects.filter(
        movie_name=request.data['movie_name'],
        hall=request.data['hall'],
        #date=request.data['date']
    )
    serializer=MovieSerializer( movies,many=True)
    return Response (serializer.data)


#10
#create anew reservation 
@api_view([ 'POST'])
def new_reservation (request):
   movies = Movie.objects.filter(
        movie_name=request.data[ 'movie_name'],
        hall=request.data['hall'],
        #date=request.data['date'],
    ).first()
   if not Movie:
        return Response(
            {"error": "Movie not found"},
            status=status.HTTP_404_NOT_FOUND
        )
     
   guest=Guest(
   name= request.data ['name'],
   mobile= request.data ['mobile'],
   email= request.data ['email'] 
   )
   guest.save()
   
   
   reservation= Reservation(
    movie = movies,
    guest = guest,
   )
   reservation.save()
   
   return Response(status=status.HTTP_201_CREATED)


#11 post generics list
class Postgenericslist(generics.ListCreateAPIView):
    queryset=Post.objects.all()
    serializer_class=PostSerializer
    permission_classes= [IsAutorOrReadOnly]
    pagination_class=Paginationlist


#post generics pk 
class Postgenerics_pk(generics.RetrieveUpdateDestroyAPIView):
    queryset=Post.objects.all()
    serializer_class=PostSerializer
    permission_classes= [IsAutorOrReadOnly]
    pagination_class=Paginationlist

    












