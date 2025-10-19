from django.shortcuts import render,redirect,get_object_or_404
from django.views import View
from blogapp.forms import UserRegisterForm,UserLoginForm
from django.contrib.auth import get_user_model
User = get_user_model()
from  django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from blogapp.models import Blog, Comment



# Create your views here.
class HomeView(View):
    def get (self,request):
        return render(request,'index.html')


class UserRegister(View):
    def get (self,request):
        form=UserRegisterForm()
        return render(request,'user_register.html',{'form':form})
    def post(self,request):
        form=UserRegisterForm(request.POST)
        if form.is_valid():
           # try:
                User.objects.create_user(**form.cleaned_data)
                messages.success(request,"register success")
                return redirect("log_view")
        else:
               messages.warning(request,"User already exist")
               return redirect('register_view')


        

class UserLogin(View):
    def get(self, request):
        form = UserLoginForm()
        return render(request, 'user_login.html', {'form': form})

    def post(self, request):
        uname = request.POST.get("username")
        psw = request.POST.get("password")
        usertype = request.POST.get("usertype")

        user = authenticate(request, username=uname, password=psw)

        if user:
            login(request, user)
            if usertype == "reader":
                messages.success(request, "Reader login successful!")
                return render(request, 'reader_home.html')
            else:
                messages.success(request, "Writer login successful!")
                return render(request, 'writer_home.html')
        else:
            # stay on the same page and show the error
            messages.error(request, "Invalid username or password. Please try again.")
            form = UserLoginForm(request.POST)
            return render(request, 'user_login.html', {'form': form})


class BlogListView(View):  # for both reader & writer
    def get(self, request):
        blogs = Blog.objects.all()
        return render(request, 'blog_list.html', {'blogs': blogs})  

class BlogDetailView(View):  # readers can comment
    def get(self, request, pk):
        blog = Blog.objects.get(id=pk)
        return render(request, 'blog_detail.html', {'blog': blog})

    def post(self, request, pk):
        content = request.POST.get("comment")
        blog = Blog.objects.get(id=pk)
        Comment.objects.create(blog=blog, user=request.user, content=content)
        return redirect('blog_detail', pk=pk)                             

class BlogCreateView(View):
    def get(self, request):
        return render(request, 'blog_create.html')

    def post(self, request):
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.FILES.get('image')
        Blog.objects.create(title=title, content=content, image=image)
        return redirect('blog_list')
        

class BlogUpdateView(View):
    def get(self, request, pk):
        blog = get_object_or_404(Blog, id=pk)
        return render(request, 'blog_edit.html', {'blog': blog})

    def post(self, request, pk):
        blog = get_object_or_404(Blog, id=pk)
        blog.title = request.POST.get('title')
        blog.content = request.POST.get('content')

        if 'image' in request.FILES:
            blog.image = request.FILES['image']
        blog.save()
        messages.success(request, "Blog updated successfully!")
        return redirect('blog_list')

    
class BlogDeleteView(View):
    def get(self, request, pk):
        blog = Blog.objects.get(id=pk)
        blog.delete()
        return redirect('blog_list')
class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect('log_view')   


