from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def cricket(request):
    return HttpResponse('<h1> Virat Kohli </h1>')

def cricket1(request):
    return render(request, 'first.html')

