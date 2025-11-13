"""
URL configuration for cinematekets project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path , include
from tekets.views import no_rest_no_model, no_rest_from_model, fbv_list, fbv_pk , cbv_list, cbv_pk, Mixins_list
from tekets.views import Mixins_pk , Generics_list, Generics_pk, Viewsets_gests ,Viewsets_reservation,Viewsets_Movies , find_movies , new_reservation,Postgenerics_pk,Postgenericslist
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token


router = DefaultRouter()
router.register('guests', Viewsets_gests)
router.register('reservation', Viewsets_reservation)
router.register('Movies', Viewsets_Movies)



urlpatterns = [
    path('admin/', admin.site.urls),
    #1
    path('api1/', view=no_rest_no_model),
    
    #2
    path('api2/', view=no_rest_from_model),
    
    #fbv
    #3  get .. post
    path('api3/',view=fbv_list),
    #4     #   get.pk , put  , delete
    path('api4/<int:pk>/', view=fbv_pk),
    
    #5 cbv post , get  ... 
    path('api5/', view=cbv_list.as_view()),
    #cbv . put . get delete
    path('api5/<int:pk>/', view=cbv_pk.as_view()),
    
    #6 mixins post get 
    path('api6/' , view=Mixins_list.as_view()),
    #mixins_pk put . get . delete
    path('api6_pk/<int:pk>/', view = Mixins_pk.as_view()),
    
    #7 generics list   post get
    path('api7/', view=Generics_list.as_view()),
    #Generics_pk >>> put get delete
    path('api7/<int:pk>/', view=Generics_pk.as_view()),
    
    #viewsets 
    path('', include(router.urls) ),
    #
    #find movie
    path('find/moves/', view=find_movies),
    
    #new_reservation
    path('fbv/newreservation/', view=new_reservation),
    
    #est url auth 
    #10 
    path('api-auth', include ('rest_framework.urls')),
    
    #token auth
    #11
    path('api-token-auth', obtain_auth_token),
    
    #12 post genericslist 
    path('postlist/',view=Postgenericslist.as_view()),
    # post generics pk
    path('apipk/<int:pk>/', view=Postgenerics_pk.as_view()),
    
]

