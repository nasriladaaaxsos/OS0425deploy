from django.shortcuts import render, HttpResponse, redirect
from . import models

# Create your views here.
def index(request):
    if request.method == "GET":
        
        context = {
            "username" : "Husni",
            "password" : "123123123"
        }
        return render(request, "index.html", context )

def login(request):
    return render(request, "login.html")

#post request
def login_post(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        myname = request.POST['newname']
        
        request.session["name"] = username
        
        print(f' {username} - {password} - {myname}')
        return redirect('homeroute')
    else:
        return render(request,"login.html")


def contactus(request):
    return render(request, "contactus.html")

def aboutus(request):
    return render(request, "aboutus.html")

def home(request):
    return render(request, "home.html")

def logout(request):
    del request.session['name']
    return render(request, "login.html")

def signup(request):
    return render(request, "signup.html")


def signup_post_request(request):
    if request.method == 'POST':
        # Views skinny , models fat 
        models.create_user(request)
        return redirect('loginroute')
    else:
        return render(request, "signup.html")
    
def show_users(request):
    if request.method == "GET":
        
        # create a function inside models that will return all users, and fill it inside dictionary
        our_users = models.get_users()
        
        context = {
            "allusers" : our_users
        }
        return render(request , "showusers.html", context)
    
    else:
        return render(request, "login.html")
    
    
def create_address(request):
    return render(request, "createAddress.html")

                            # 7
def delete_user_by_id(request):
    id = request.POST['user_id']
    user = models.User.objects.get( id = id)
    user.delete()
    return redirect('homeroute')

def edit_user_info(request, id):
    user = models.User.objects.get( id = id)
    
    context = {
        'user' : user
    }
    
    
    return render(request, "edituser.html" , context)
def update(request) :
    if  request.method == "POST" :
        firstname= request.POST['firstname']
        lastname = request.POST['lastname']
        username = request.POST['username']
        password = request.POST['password']
        id = request.POST['id']
        
        user = models.User.objects.get( id = id)
        
        user.firstname = firstname
        user.lastname  =lastname
        user. password = password
        user.username = username
        
        user.save()
        
        return redirect('homeroute')
        #update user using ORM and redirect to home page
    else:
        return render(request, "home.html")