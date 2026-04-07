from django.contrib import admin
from .models import Enrollment, Program, TrainerProfile, User

# Register your models here.
admin.site.register(User)
admin.site.register(TrainerProfile)
admin.site.register(Program)
admin.site.register(Enrollment)