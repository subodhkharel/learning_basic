from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Course(models.Model):
    course_name = models.CharField(max_length=50)
    description = models.TextField()
    duration = models.PositiveIntegerField(default=1, help_text="Duration in weeks")
    course_image = models.ImageField(upload_to="course_images", blank=True, null=True)

    def __str__(self):
        return f"{self.course_name}"

    class Meta:
        verbose_name_plural = "course"


class Lesson(models.Model):
    # lesson chahi couse link
    course = models.ForeignKey(Course, related_name="lesson", on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    order = models.PositiveIntegerField()


class Trainer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    expertise = models.CharField(max_length=25)
    trainer_photo = models.ImageField(upload_to="trainers_img", blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    enrolled_course = models.ForeignKey(
        Course, on_delete=models.SET_NULL, blank=True, null=True
    )
    is_active = models.BooleanField(default=False)
    student_photo = models.ImageField(upload_to="students_img", blank=True, null=True)
    trainer = models.ForeignKey(
        Trainer, on_delete=models.SET_NULL, blank=True, null=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)
