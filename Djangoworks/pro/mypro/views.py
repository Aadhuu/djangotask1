from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def first(request):
    return HttpResponse("FIRST PAGE")

def second(request):
    return HttpResponse("SECOND PAGE")