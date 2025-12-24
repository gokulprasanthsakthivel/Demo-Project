from django.urls import path
from food.views import *
app_name='goku'
urlpatterns=[
    path('cricket/', cricket, name='cricket'),
    path('cricket1/', cricket1, name='cricket1'),
]