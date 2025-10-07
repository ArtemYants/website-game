from django import forms
from .models import games
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class game_form(forms.ModelForm):
    class Meta:
        model = games
        fields = ["name", "year", "genre", "publisher", "platform"]
    def clean_name(self):
        name = self.cleaned_data["name"]
        if not name:
            raise forms.ValidationError("Please fill the 'name' stroke")
        return name
    
    def clean_year(self):
        year = self.cleaned_data["year"]
        if not year:
            raise forms.ValidationError("Please fill the 'year' stroke")
        return year
    
    def clean_genre(self):
        genre = self.cleaned_data["genre"]
        if not genre:
            raise forms.ValidationError("Please fill the 'genre' stroke")
        return genre
    
    def clean_publisher(self):
        publisher = self.cleaned_data["publisher"]
        if not publisher:
            raise forms.ValidationError("Please fill the 'publisher' stroke")
        return publisher
    
    def clean_platform(self):
        platform = self.cleaned_data["platform"]
        if not platform:
            raise forms.ValidationError("Please fill the 'platform' stroke")
        return platform

class register(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ("username", "password1", "password2", "email")
    def save(self, commit = True):
        User1 = super().save(commit = False)
        User1.email = self.cleaned_data["email"]
        if commit:
            User1.save()
        return User1
