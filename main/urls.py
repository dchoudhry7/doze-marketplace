from django.urls import path
from main import views

urlpatterns = [
    path('', views.home, name='home'),
    path('programs/', views.program_list, name='program_list'),
    path('enroll/<int:program_id>/', views.enroll_program, name='enroll_program'),
    path('my-enrollments/', views.my_enrollments, name='my_enrollments'),
    path('trainer-dashboard/', views.trainer_dashboard, name='trainer_dashboard'),
    path('my-programs/', views.my_programs, name='my_programs'),
    path('create-program/', views.create_program, name='create_program'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('signup/', views.user_signup, name='signup'),
    path('create-trainer-profile/', views.create_trainer_profile, name='create_trainer_profile'),
    path('program/<int:program_id>/', views.program_detail, name='program_detail'),
    path('edit-program/<int:program_id>/', views.edit_program, name='edit_program'),
    path('delete-program/<int:program_id>/', views.delete_program, name='delete_program'),
    path('api/programs/', views.api_program_list),
    path('api/program/<int:program_id>/', views.api_program_detail),
    path('api/program/create/', views.api_create_program),
    path('api/program/update/<int:program_id>/', views.api_update_program),
    path('api/program/delete/<int:program_id>/', views.api_delete_program),
    path('api/login/', views.api_login),
    path('api/logout/', views.api_logout),
]