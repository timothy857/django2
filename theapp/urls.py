from django2.urls import path
from theapp import views
urlpatterns=[
    path('',views.home,name='my home'),
    
]