from django.urls import path
from .views import home, about, contact, delete_todo, complete_todo

urlpatterns = [
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("contact/", contact, name="contact"),  # <-- हे जरूरी आहे
    path("complete/<int:id>/", complete_todo, name="complete_todo"),
    path("delete/<int:id>/", delete_todo, name="delete_todo"),
]
