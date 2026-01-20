from django.shortcuts import render
from django.http import HttpResponse

from django.shortcuts import render

def set_number(request, value):
    response = render(request, "cookies.html", {
        "message": f"Значение {value} сохранено", "value": value, 
    })
    response.set_cookie("number", value)
    return response

def show_number(request):
    value = request.COOKIES.get("number")
    return render(request, "cookies.html", {
        "value": value
    })