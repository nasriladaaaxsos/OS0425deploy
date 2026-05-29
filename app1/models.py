from django.db import models

# Create your models here.
class User(models.Model):
    firstname = models.CharField(max_length=50)
    lastname = models.CharField(max_length=50)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
class Address(models.Model):
    city = models.CharField(max_length=30)
    streetNumber = models.IntegerField()
    apartmentNum = models.IntegerField()
    country = models.CharField(max_length=30,default="Test")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

def create_user(request):
    firstname = request.POST['firstname']
    lastname = request.POST['lastname']
    username = request.POST['username']
    user_password = request.POST['password']
    User.objects.create( firstname = firstname, lastname = lastname, username = username, password = user_password)


def get_users():
    users = User.objects.all()
    return users 