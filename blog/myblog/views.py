from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from .models import BlogPost, Contact
from .decorators import admin_only
from .forms import BlogPostForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, logout, login
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage


# Create your views here.

@admin_only
def admin_dashboard(request):
    if not request.user.is_superuser:
        messages.warning(request, 'You do not have permission to access this page.')
        return redirect('user_dashboard')
    
    blogpost = BlogPost.objects.all().order_by('-created_at')
    context = {
        'blogpost': blogpost,
        'admin_user': request.user
    }
    return render(request, 'admin_dashboard.html', context)
def user_dashboard(request):
    blogpost_list = BlogPost.objects.all().order_by('-created_at')
    
    paginator = Paginator(blogpost_list, 3)  # Show 3 blog posts per page
    page = request.GET.get('page')  # Get the page number from URL

    try:
        blogpost = paginator.page(page)
    except PageNotAnInteger:
        blogpost = paginator.page(1)
    except EmptyPage:
        blogpost = paginator.page(paginator.num_pages)

    context = {
    'blogpost': blogpost,
    'total_posts': BlogPost.objects.count(),
    'published_posts': BlogPost.objects.count(),  
    'user': request.user
}
    return render(request, 'user_dashboard.html', context)


@admin_only
def addblogpost(request):
    if not request.user.is_superuser:
        messages.warning(request, 'You do not have permission to access this page.')
        return redirect('user_dashboard')
        
    if  request.method  == 'POST':
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = BlogPostForm()
    blogpost =  BlogPost.objects.all()

    return render(request, 'addblogpost.html', {'form': form, 'blogpost': blogpost})

@admin_only
def editblogpost(request, pk):
    # Additional check to ensure only superusers can access
    if not request.user.is_superuser:
        messages.warning(request, 'You do not have permission to access this page.')
        return redirect('user_dashboard')
        
    blogpost  =  get_object_or_404(BlogPost, pk=pk)
    if request.method =='POST':
        form = BlogPostForm(request.POST,request.FILES, instance = blogpost)
        if  form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = BlogPostForm(instance=blogpost)
    return render(request,'editblogpost.html',{'form':form})

@admin_only
def deleteblogpost(request, pk):
    # Additional check to ensure only superusers can access
    if not request.user.is_superuser:
        messages.warning(request, 'You do not have permission to access this page.')
        return redirect('user_dashboard')
        
    blogpost = get_object_or_404(BlogPost, pk = pk)
    blogpost.delete()
    return  redirect('admin_dashboard')



def viewblogpost(request):
    blogpost = BlogPost.objects.all()
    return  render(request, 'viewblogpost.html', {'blogpost': blogpost})

def single_blog_post(request, pk):
    blogpost = get_object_or_404(BlogPost, pk=pk)
    return render(request, 'singleblogpost.html', {'blogpost': blogpost})



def signup_view(request):
    if request.method =='POST':
        username = request.POST.get('username')
        email  =  request.POST.get('email')
        password  = request.POST.get('password')
        conform_password = request.POST.get('confirm_password')
        if password != conform_password:
            return HttpResponse("Passwords do not match")
        
        user =  User.objects.create_user(username=username, email=email, password=password)
        user.save()
        return redirect('login')
    return render(request, 'signup.html')

def login_view(request):
    if request.method =='POST':
        username = request.POST.get('username')
        password =  request.POST.get('password')
        user = authenticate(request, username = username, password=password)
        if  user is  not None:
            if user.is_staff and user.is_superuser:
                login(request, user)
                return redirect('admin_dashboard')
            else:
                login(request, user)
                return  redirect('user_dashboard')
    
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact_view(request):
    if request.method =='POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        contact = Contact.objects.create(name=name, email = email, message= message)
        contact.save()
    return render(request, 'contact.html')