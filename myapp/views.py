# from django.http import HttpResponse

# # Create your views here.
# def home(request):
#     return HttpResponse("Hello, welcome to my app!")


from django.shortcuts import render
from .models import TodoItem


def home(request):
    return render(request, 'home.html')


def todos(request):
    todo_items = TodoItem.objects.all()
    return render(request, 'todos.html',
                  {
                      'todo_items': todo_items
                  }
                  )
