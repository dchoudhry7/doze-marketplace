from pyexpat.errors import messages
from django.shortcuts import render, redirect, get_object_or_404
from main.models import Enrollment, Program, TrainerProfile, User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ProgramSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework.authtoken.models import Token

# Create your views here.
def home(request):
    sort = request.GET.get('sort')

    programs = Program.objects.select_related('trainer__user')

    if sort == 'asc':
        programs = programs.order_by('price')
    elif sort == 'desc':
        programs = programs.order_by('-price')

    programs = programs[:6]

    return render(request, 'home.html', {'programs': programs})

def user_signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')

        if not username or not password or not role:
            messages.error(request, "All fields are required.")
            return redirect("signup")
        
        if role not in ['Client', 'Provider']:
            messages.error(request, "Invalid role selected.")
            return redirect("signup")
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("signup")
        
        user = User.objects.create_user(username=username, password=password, role=role)
        messages.success(request, "Account created successfully. Please log in.")
        return redirect("login")
    
    return render(request, 'signup.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')

    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')

# CLIENT VIEWS
def program_list(request):
    programs = Program.objects.all()
    sort = request.GET.get('sort')

    if sort == 'asc':
        programs = programs.order_by('price')
    elif sort == 'desc':
        programs = programs.order_by('-price')

    return render(request, 'program_list.html', {'programs': programs})

@login_required
def enroll_program(request, program_id):
    if request.user.role != 'Client':
        messages.error(request, "Only clients can enroll in programs.")
        return redirect("home")
    
    program = get_object_or_404(Program, id=program_id)

    if Enrollment.objects.filter(client=request.user, program=program).exists():
        messages.warning(request, "You are already enrolled in this program.")
        return redirect("program_detail", program_id=program.id)

    Enrollment.objects.create(client=request.user, program=program)

    messages.success(request, "You have successfully enrolled in the program.")
    return redirect("my_enrollments")

@login_required
def my_enrollments(request):
    if request.user.role != 'Client':
        messages.error(request, "Only clients can view their enrollments.")
        return redirect("home")
    
    enrollments = Enrollment.objects.filter(client=request.user).select_related('program__trainer__user')

    return render(request, 'my_enrollments.html', {'enrollments': enrollments})

# PROVIDER VIEWS
@login_required
def trainer_dashboard(request):
    if request.user.role != 'Provider':
        messages.error(request, "Only providers can access the trainer dashboard.")
        return redirect("home")
    
    if not request.user.is_approved:
        messages.error(request, "Your account is not approved yet.")
        return redirect("home")

    enrollments = Enrollment.objects.filter(program__trainer__user=request.user).select_related('client', 'program', 'program__trainer__user')
    return render(request, 'trainer_dashboard.html', {'enrollments': enrollments})

@login_required
def create_program(request):
    if request.user.role!= 'Provider':
        messages.error(request, "Only providers can create programs.")
        return redirect("home")
    
    if not request.user.is_approved:
        messages.error(request, "Your account is not approved yet.")
        return redirect("home")

    # trainer = get_object_or_404(TrainerProfile, user=request.user)
    trainer = TrainerProfile.objects.filter(user=request.user).first()

    if not trainer:
        messages.error(request, "You have not created your profile. Please create it first.")
        return redirect("create_trainer_profile")

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        duration_weeks = request.POST.get('duration_weeks')
        price = request.POST.get('price')

        if not title or not description or not duration_weeks or not price:
            messages.error(request, "All fields are required.")
            return redirect("create_program")
        
        Program.objects.create(trainer=trainer, title=title, description=description, duration_weeks=duration_weeks, price=price)

        messages.success(request, "Program created successfully.")
        return redirect("trainer_dashboard")
    
    return render(request, 'create_program.html')

@login_required
def my_programs(request):
    if request.user.role != 'Provider':
        messages.error(request, "Only providers can view their programs.")
        return redirect("home")
    
    if not request.user.is_approved:
        messages.error(request, "Your account is not approved yet.")
        return redirect("home")
    
    trainer = TrainerProfile.objects.filter(user=request.user).first()
    if not trainer:
        messages.error(request, "You have not created your profile. Please create it first.")
        return redirect("create_trainer_profile")
    programs = Program.objects.filter(trainer=trainer)

    return render(request, 'my_programs.html', {'programs': programs})

@login_required
def edit_program(request, program_id):
    if request.user.role != 'Provider':
        messages.error(request, "Only providers can edit programs.")
        return redirect("home")
    
    if not request.user.is_approved:
        messages.error(request, "Your account is not approved yet.")
        return redirect("home")
    
    program = get_object_or_404(Program, id=program_id, trainer__user=request.user)

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        duration_weeks = request.POST.get('duration_weeks')
        price = request.POST.get('price')

        if not title or not description or not duration_weeks or not price:
            messages.error(request, "All fields are required.")
            return redirect("edit_program", program_id=program.id)
        
        program.title = title
        program.description = description
        program.duration_weeks = int(duration_weeks)
        program.price = float(price)
        program.save()

        messages.success(request, "Program updated successfully.")
        return redirect("my_programs")
    
    return render(request, 'edit_program.html', {'program': program})

@login_required
def delete_program(request, program_id):
    if request.user.role != 'Provider':
        messages.error(request, "Only providers can delete programs.")
        return redirect("home")
    
    if not request.user.is_approved:
        messages.error(request, "Your account is not approved yet.")
        return redirect("home")
    
    program = get_object_or_404(Program, id=program_id, trainer__user=request.user)

    if request.method == 'POST':
        program.delete()
        messages.success(request, "Program deleted successfully.")
        return redirect("my_programs")
    
    return render(request, 'delete_program.html', {'program': program})

@login_required
def create_trainer_profile(request):

    if request.user.role != 'Provider':
        messages.error(request, "Only providers can create a profile.")
        return redirect("home")
    
    if not request.user.is_approved:
        messages.error(request, "Your account is not approved yet.")
        return redirect("home")
    
    # Check if profile already exists
    if TrainerProfile.objects.filter(user=request.user).exists():
        messages.warning(request, "Profile already exists.")
        return redirect("trainer_dashboard")
    
    if request.method == 'POST':
        bio = request.POST.get('bio')
        experience = request.POST.get('experience')
        specialization = request.POST.get('specialization')

        if not bio or not experience or not specialization:
            messages.error(request, "All fields are required.")
            return redirect("create_trainer_profile")

        TrainerProfile.objects.create(
            user=request.user,
            bio=bio,
            experience=int(experience),
            specialization=specialization
        )

        messages.success(request, "Profile created successfully.")
        return redirect("trainer_dashboard")
    
    return render(request, 'create_trainer_profile.html')

def program_detail(request, program_id):
    program = get_object_or_404(
        Program.objects.select_related('trainer__user'),
        id=program_id
    )

    is_enrolled = False
    if request.user.is_authenticated and request.user.role == 'CLIENT':
        is_enrolled = Enrollment.objects.filter(client=request.user, program=program).exists()

    return render(request, 'program_detail.html', {'program': program, 'is_enrolled': is_enrolled})

@api_view(['GET'])
def api_program_list(request):
    programs = Program.objects.all()
    serializer = ProgramSerializer(programs, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def api_program_detail(request, program_id):
    program = get_object_or_404(Program, id=program_id)
    serializer = ProgramSerializer(program)
    return Response(serializer.data)

# @api_view(['POST'])
# @permission_classes([IsAuthenticated])
# def api_create_program(request):

#     serializer = ProgramSerializer(data=request.data)

#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)

#     return Response(serializer.errors)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def api_create_program(request):

    user = request.user

    if user.role != 'PROVIDER':
        return Response({"error": "Only providers can create programs."}, status=403)

    if not user.is_approved:
        return Response({"error": "Your account is not approved."}, status=403)

    trainer = get_object_or_404(TrainerProfile, user=user)

    data = request.data.copy()
    data['trainer'] = trainer.id

    serializer = ProgramSerializer(data=data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)

    return Response(serializer.errors, status=400)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def api_update_program(request, program_id):

    program = get_object_or_404(Program, id=program_id)

    if program.trainer.user != request.user:
        return Response({"error": "Not allowed"}, status=403)

    serializer = ProgramSerializer(program, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def api_delete_program(request, program_id):

    program = get_object_or_404(Program, id=program_id)

    if program.trainer.user != request.user:
        return Response({"error": "Not allowed"}, status=403)

    program.delete()

    return Response({"message": "Program deleted successfully"}, status=204)

@api_view(['POST'])
def api_login(request):

    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'token': token.key
        })

    return Response({'error': 'Invalid credentials'}, status=400)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def api_logout(request):

    request.user.auth_token.delete()

    return Response({"message": "Logged out successfully"})