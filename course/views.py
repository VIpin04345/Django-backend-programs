from django.shortcuts import render  # type: ignore
from django.http import HttpResponse # type: ignore


# Create your views here.
def learn_django(request):
    return HttpResponse('<h1>hello django<h1>')


def hello(request):
    return HttpResponse("hello world")