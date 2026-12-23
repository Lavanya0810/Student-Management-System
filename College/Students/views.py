from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse
from .models import Student
# from .forms import StudentForm
from .forms import StudentModelForm,StudentForm,RegisterForm
from django.db.models import Q
from django.core.paginator import Paginator
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required,permission_required
from django.contrib.auth.models import Group
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import StudentSerializer
from rest_framework import status
from django.views.generic import ListView,DetailView,CreateView,UpdateView,TemplateView,DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin,PermissionRequiredMixin,UserPassesTestMixin
from rest_framework.generics import GenericAPIView,ListCreateAPIView,RetrieveUpdateDestroyAPIView,ListAPIView
from rest_framework.mixins import ListModelMixin,CreateModelMixin
from rest_framework.viewsets import ViewSet,ModelViewSet
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated,IsAdminUser
from rest_framework.filters import SearchFilter,OrderingFilter
from .signals import student_registered

import json
from django.http import JsonResponse 
from django.views.decorators.csrf import ( ensure_csrf_cookie,
csrf_protect ) 
from django.views.decorators.http import require_GET,require_POST
from django.contrib.auth.models import User 
from django.contrib.auth import authenticate, login, logout
# Create your views here.

# def intro(request):
#     name = "lavanya"
#     return render(request,'students/intro.html',{"name":name})

def home(request):
    return render(request,'students/home.html')

def about(request):
    return render(request,'students/about.html')

def contact(request):
    return render(request,'students/contact.html')

@login_required
@permission_required('students.view_student',raise_exception=True)
def slist(request):
    # students = Student.objects.all().order_by('id')
    students = Student.objects.select_related('department','profile').prefetch_related('subjects').order_by('id')
    paginator = Paginator(students,4)
    page_num = request.GET.get('page')
    page_obj = paginator.get_page(page_num)
    
    return render(request,'students/slist.html',{"students":page_obj,"page_obj":page_obj})

@login_required
@permission_required('students.change_student',raise_exception=True)
def student_update(request,id):

    student = get_object_or_404(Student,id=id)

    if request.method == "POST":
        form = StudentModelForm(request.POST,instance=student)
        if form.is_valid():
           form.save()
           return redirect('slist')
    else:
        form = StudentModelForm(instance=student)
        

    return render(request,'students/student_update.html',{"student":student,"form":form})

@login_required
@permission_required('students.delete_student',raise_exception=True)
def student_delete(request,id):
    student = get_object_or_404(Student,id=id)
    if request.method == "POST":
        student.delete()
        messages.success(request,'student deleted successfully')
        return redirect('slist')
    return render(request,'students/student_confirm_delete.html',{'student':student})

@login_required
@permission_required('students.add_student',raise_exception=True)
def student_create(request):

    if request.method == "POST":
          
        form = StudentModelForm(request.POST)

        if form.is_valid():
             
            form.save()
            messages.success(request,'student created successfully')
            
            return redirect('slist')
    else:
        form = StudentModelForm()

    return render(request,'students/student_create.html',{"form":form})      

def student_search(request):
    if request.method == "GET":
        query = request.GET.get('q')
        students = Student.objects.all()
        
        if query:

            students = students.filter(
            Q (name__icontains=query) |
            Q (email__icontains=query)
        )
    return render(request,'students/student_search.html',{'students':students,'query':query})    

def upload_student(request):
    if request.method == "POST":
        form = StudentForm (request.POST,request.FILES)

        if form.is_valid():
          form.save()
          messages.success(request,'student updated successfully')

          return redirect('slist')
    else:
        form =StudentForm()

    return render(request,'students/upload_student.html',{'form':form})

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            student_group = Group.objects.get(name = 'student')
            user.groups.add(student_group)
            messages.success(request,'student added successfully')
            return redirect('login')

    else:
        form = RegisterForm()
    return render(request,'students/register.html',{'form':form})


def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('slist')
    else:
        form = AuthenticationForm()
    return render(request,'students/login.html',{'form':form})

def user_logout(request):
    if request.method == "POST":
        logout(request)
        return render('slist')

            
def create_session(request):
    request.session ['username'] = 'Radha'
    request.session ['course'] = 'python fullstack'
    return HttpResponse('Session is created')  

def get_session(request):
    username = request.session.get('username')
    course = request.session.get('course')
    return render(request,'students/session.html',{'username':username,'course':course}) 

def delete_session(request):
    request.session.pop('username',None)
    return HttpResponse('session is deleted')
    # return render(request,'students/session.html')

def user_session(request):
    request.session['username']=request.user.username
    request.session['course']=request.user.course
    return render(request,'students/session.html')

def create_cookie(request):
    response = HttpResponse('cookie is created')
    response.set_cookie('username','Radha')
    return response

def get_cookie(request):
    username = request.COOKIES.get('username')
    return HttpResponse(username)

def delete_cookie(request):
    response = HttpResponse('cookie is deleted')
    response.delete_cookie('username')
    return response

def message_demo(request):
    messages.success(request,'student added successfully')
    return redirect('slist')

@login_required
def dashboard(request):
    return render(request,'students/dashboard.html') 

@api_view(['GET'])
def student_api_list(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def student_api_create(request):
    serialzer =StudentSerializer(data=request.data)
    if serialzer.is_valid():
        serialzer.save()
        return Response(serialzer.data,status=status.HTTP_201_CREATED)
    return Response(serialzer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT','PATCH'])
def student_api_update(request,id):
    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return Response(
            {"error":"student not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    partial = request.method == "PATCH"
    serializer = StudentSerializer(
        student,
        data = request.data,
        partial = partial

    )
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def student_api_delete(request,id):
    try:
        student = Student.objects.get(id=id)
    except Student.DoesNotExist:
        return Response(
                    {"error":"student not found"},
                    status=status.HTTP_404_NOT_FOUND
                )
    student.delete()
    return Response({"message":"student deleted successfully"},status=status.HTTP_200_OK)

class StudentListView(LoginRequiredMixin,ListView):
    model = Student
    template_name = 'students/slist.html'
    context_object_name = "students"
    login_url ='login'

class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'


class StudentCreateView(LoginRequiredMixin,CreateView):
    model = Student
    fields = '__all__'
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('slist')

class StudentUpdateView(LoginRequiredMixin,UpdateView):
    model = Student
    fields = '__all__'
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('slist')

class StudentDeleteView(LoginRequiredMixin,DeleteView):
    model = Student
    template_name = 'students/student_delete.html'
    success_url = reverse_lazy('slist')

class AboutView(TemplateView):
    template_name = 'students/about.html'

class StudentPermissionView(LoginRequiredMixin,PermissionRequiredMixin,ListView):
     model = Student
     template_name = 'students/slist.html'
     context_object_name = 'students'
     permission_required = 'students.view_student'

class StudentStaffView(LoginRequiredMixin,UserPassesTestMixin,ListView):
     model = Student
     template_name = 'students/slist.html'
     context_object_name = 'students'

     def test_func(self):
         return self.request.user.is_staff

class StudentListApi(GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    def get(self,request):
        students = self.get_queryset()
        serializer = self.get_serializer(students,many=True)
        return Response(serializer.data)

class StudentListCreateApi(GenericAPIView,ListModelMixin,CreateModelMixin):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self,request):
        return self.list(request)

    def post(self,request):
        return self.create(request)

class StudentListCreateApi(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer   

class StudentDetailApi(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentViewSet(ViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def list(self,request):
        return Response({"message":"student list is created"})

    def create(self,request):
        return Response({"message":"student created successfully"})

class StudentModelViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class StudentAuthView(ListAPIView):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self,request):
        return Response({
            "message":"student authentication successfull",
            "username":request.user.username
        })

class AdminStudentView(ListCreateAPIView):
    permission_classes = [IsAdminUser]
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class StudentFilterView(ListAPIView):
    serializer_class = StudentSerializer

    def get_queryset(self):
        course = self.request.query_params.get('course')
        if course:
            return Student.objects.filter(course=course)
        return Student.objects.all()

class SearchStudentView(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    search_fields = ["name","email"]
    filter_backends = [SearchFilter]

class OrderStudentView(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filter_backends = [OrderingFilter]
    ordering_fileds = ["name","age"]
    ordering = ["name"]

def register_student(request):
    student_registered.send(sender=None)
    return HttpResponse("Register Successfull")

class StudentAuthView(ListAPIView):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self,request):
        return Response({
            "message":"student autentication succesfull",
            "username":request.user.username
        })


class AdminStudentView(ListAPIView):
    permission_classes = [IsAdminUser]
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentFilterView(ListAPIView):
    serializer_class = StudentSerializer 

    def get_queryset(self):
        course = self.request.query_params.get('course')
        if course:
            return Student.objects.filter(course=course)
        return Student.objects.all()


class SerchStudentView(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer 
    search_fields = ["name","email"]
    filter_backends = [SearchFilter]

class OrderStudentView(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer 
    filter_backends = [OrderingFilter]
    ordering_fields = ["name","age"]
    ordering = ["name"]


def register_student(request):
    student_registered.send(sender=None)
    return HttpResponse("Register successfull")


@ensure_csrf_cookie
@require_GET
def csrf_api(request):
    return JsonResponse({ "message": "CSRF cookie created" })



@csrf_protect 
@require_POST 
def register_api(request):
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse(
            {"error": "Invalid request data"},
                status=400
            )
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    confirm_password = data.get('confirmPassword')
    if not username or not email or not password:
        return JsonResponse(
            {"error": "All fields are required"},
                status=400
            )
    if password != confirm_password:
        return JsonResponse(
            {"error": "Passwords do not match"},
        status=400
    )
    if len(password) < 8:
        return JsonResponse(
            {"error": "Password must contain at least 8 characters"},
                status=400
        )
    if User.objects.filter(username=username).exists():
        return JsonResponse(
            {"error": "Username already exists"},
                status=400
            )
    if User.objects.filter(email=email).exists():
        return JsonResponse(
            {"error": "Email already exists"},
                status=400
            )
    User.objects.create_user(
        username=username,
        email=email,
        password=password
    )
    return JsonResponse(
        {"message": "Registration successful"},
            status=201
        )


@csrf_protect 
@require_POST 
def login_api(request):
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse(
            {"error": "Invalid request data"},
                status=400
            )
    username = data.get('username')
    password = data.get('password')
    user = authenticate(
        request,
        username=username,
        password=password
    )
    if user is not None:
        login(request, user)
        return JsonResponse({
        "message": "Login successful",
        "username": user.username
    })
    return JsonResponse(
        {"error": "Invalid username or password"},
            status=400
        )


@csrf_protect 
@require_POST 
def logout_api(request):
    if request.user.is_authenticated:
        logout(request)
        return JsonResponse({
            "message": "Logout successful"
        })
    return JsonResponse(
        {"error": "User is not logged in"},
            status=401
        )








    












    




    
    
    



# def about(request):
#     return HttpResponse("<h1>Welcome to About Page</h1>")
      
