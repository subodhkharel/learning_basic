from django.contrib import admin

# Register your models here.
from .models import Course, Lesson, Trainer, Student, Enrollment


class CourseAdmin(admin.ModelAdmin):
    list_display = ["id", "course_name", "duration", "description", "course_image"]
    list_filter = ["course_name"]
    search_fields = ["course_name", "duration"]
    ordering = ["id"]


class LessonAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "content", "order"]

    search_fields = ["course"]
    ordering = ["id"]


class TrainerAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "first_name",
        "last_name",
        "email",
        "trainer_photo",
        "expertise",
    ]

    search_fields = ["email", "expertise"]
    list_filter = ["email", "expertise"]
    ordering = ["id"]


class StudentAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "first_name",
        "last_name",
        "email",
        "trainer",
        "is_active",
        "enrolled_course",
    ]

    search_fields = ["email", "trainer", "enrolled_course"]
    list_filter = ["enrolled_course"]
    ordering = ["id"]


admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Trainer, TrainerAdmin)
admin.site.register(Student, StudentAdmin)
admin.site.register(Enrollment)
