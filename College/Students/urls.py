from django.urls import path
from . import views
from .views import StudentDetailView,StudentListView,StudentCreateView,StudentUpdateView,StudentDeleteView,AboutView,StudentPermissionView,StudentStaffView,StudentListApi,StudentListCreateApi,StudentViewSet,StudentModelViewSet,StudentDetailApi,StudentAuthView,AdminStudentView,StudentFilterView,SearchStudentView,OrderStudentView
from rest_framework.routers import DefaultRouter
from .views import register_student
# from .views import student_api

urlpatterns =[
    # path('',views.intro),
    path('', views.home,name='home'),
    # path('about/',views.about,name='about'),
    path('about/',AboutView.as_view(),name="about"),
    path('contact/',views.contact,name='contact'),
    path('slist/',views.slist,name='slist'),
    # path('update/<int:id>/',views.student_update,name='student_update'),
    # path('delete/<int:id>/',views.student_delete,name='student_delete'),
    path('create/',views.student_create,name='student_create'),
    path('search/',views.student_search,name="student_search"),
    path('upload-student/',views.upload_student,name="upload_student"),
    path('register/',views.register,name="register"),
    path('login/',views.user_login,name="login"),
    path('logout/',views.user_logout,name   ="logout"),
    path('create-session/',views.create_session,name="create_session"),
    path('get-session/',views.get_session,name="get_session"),
    path('delete-session/',views.delete_session,name="delete_session"),
    path('create-cookie/',views.create_cookie,name="create_cookie"),
    path('get-cookie/',views.get_cookie,name="get_cookie"),
    path('delete-cookie/',views.delete_cookie,name="delete_cookie"),
    path('dashboard/',views.dashboard,name="dashboard"),
    path('api/students/',views.student_api_list,name="student_api_list"),
    path('api/students/create/',views.student_api_create,name="student_api_create"),
    path('api/students/update/<int:id>/',views.student_api_update,name="student_api_update"),
    path('api/students/<int:id>/delete/',views.student_api_delete,name="student_api_delete"),
    path('students/',StudentListView.as_view(),name="student_list"),
    path('student/detail/<int:pk>/',StudentDetailView.as_view(),name="student_detail"),
    path('student/add/',StudentCreateView.as_view(),name="student_create"),
    path('student/update/<int:pk>/',StudentUpdateView.as_view(),name="student_update"),
    path('student/delete/<int:pk>/',StudentDeleteView.as_view(),name="student_delete"),
    path('permission-students/',StudentPermissionView.as_view(),name="student_permission"),
    path('staff-students/',StudentStaffView.as_view(),name="student_staff"),
    path('generic/students/',StudentListApi.as_view(),name="generic_students"),
    path('mixins/students/',StudentListCreateApi.as_view(),name="mixins_students"),
    path('concrete/students/',StudentListCreateApi.as_view(),name="concrete_students"),
    path('concrete/students/<int:pk>/',StudentDetailApi.as_view(),name="concrete-student"),
    path('viewset/students/',StudentViewSet.as_view({'get':'list','post':'create'})),
    path('modelviewset/',StudentModelViewSet.as_view({'get':'list','post':'create'})),
    path('modelviewset/<int:pk>/',StudentModelViewSet.as_view({'put':'update','patch':'partial_update','delete':'destory'})),
    path('auth/',StudentAuthView.as_view(),name="student-auth"),
    path('student/auth/',AdminStudentView.as_view(),name="admin"),
    path('student-filter/',StudentFilterView.as_view(),name="filter-student"),
    path('search-student/',SearchStudentView.as_view(),name="search-student"),
    path('order-student/',OrderStudentView.as_view(),name="order-student"), 
    path('register/student/',register_student),
    path('api/auth/csrf/', views.csrf_api, name='csrf_api'),
    path('api/auth/register/', views.register_api, name='register_api'),
    path('api/auth/login/', views.login_api, name='login_api'),
    path('api/auth/logout/', views.logout_api, name='logout_api')

    # path('about/', views.about),
]  

router = DefaultRouter()
router.register('router/students',StudentModelViewSet,
    basename='router-student')

urlpatterns += router.urls