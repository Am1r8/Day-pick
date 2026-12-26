import os

from django.shortcuts import render
import requests
from urllib.request import urlretrieve

apiKey = os.environ.get('NASA_API_KEY', 'DEMO_KEY')


def show(request):
    URL_APOD = "https://api.nasa.gov/planetary/apod"
    params = {
        'api_key':apiKey,
        'hd':'True'
    }
    response = requests.get(URL_APOD,params=params).json()
    print(response)
    data= {'url': response.get('hdurl'), 'explanation': response.get('explanation'), 'title': response.get('title')}
    context= {
        'data': data
    }
    return render(request, "home.html", context)


