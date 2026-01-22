from django import forms

class ToDoform(forms.Form):

    title = forms.CharField()
    description = forms.CharField()