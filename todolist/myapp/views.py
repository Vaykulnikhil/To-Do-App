from django.shortcuts import render, HttpResponse, redirect,get_object_or_404
from django.views import View
from .forms import ToDoform
from .models import ToDoModel

def home(request):
    if request.method == 'POST':
        form=ToDoform(request.POST)
        

    
        if form.is_valid():
            my_data_model =ToDoModel()

            my_data_model.title = form['title'].value()
            my_data_model.description = form['description'].value()
            # my_data_model.is_completed = form['is_completed'].value()

            my_data_model.save()

            return redirect('home')

    pending_todos=ToDoModel.objects.filter(is_completed__exact=0)
        
    completed_todos=ToDoModel.objects.filter(is_completed__exact=1)

    todo_data = ToDoModel.objects.values()    
    data = {
        'form': ToDoform,
        'todo_data' : list(todo_data),
        'pending_todos':pending_todos,
        'completed_todos':completed_todos
    }

    return render(request, 'home.html', context=data)


def complete_todo(request, id):
    if request.method == "POST":
        todo = get_object_or_404(ToDoModel, id=id)
        todo.is_completed = True
        todo.save()
    return redirect("home")

        
def delete_todo(request, todo_id):

    if request.method == 'POST':
        mymodel = ToDoModel.objects.get(id=todo_id)

        mymodel.is_completed = 1

        mymodel.delete()

        return redirect("home")
    
    return HttpResponse('hi')

class Home(View):

    def get(self, request):
        pending_todos = ToDoModel.objects.filter(is_completed=False)
        completed_todos = ToDoModel.objects.filter(is_completed=True)
        todo_data = ToDoModel.objects.all()

        context = {
            "form": ToDoform(),
            "todo_data": todo_data,
            "pending_todos": pending_todos,
            "completed_todos": completed_todos,
        }

        return render(request, "home.html", context)
    # return render(request, 'home.html', context=data)

def post(self,request):
        
        
        form=ToDoform(request.POST)
        

    
        if form.is_valid():
            my_data_model =ToDoModel()

            my_data_model.title = form['title'].value()
            my_data_model.description = form['description'].value()
            # my_data_model.is_completed = form['is_completed'].value()

            my_data_model.save()

            return redirect('home')


def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')
