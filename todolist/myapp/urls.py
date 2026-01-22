from django.urls import path
from .views import home, delete_todo, complete_todo

urlpatterns = [
    path("", home, name="home"),
    path("complete/<int:id>/", complete_todo, name="complete_todo"),
    path("delete/<int:id>/", delete_todo, name="delete_todo"),
]
