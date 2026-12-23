from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator

# Create your models here.

class Student(models.Model):
    GENDER_CHOICES = [
        ("M", "Male"),
        ("F", "Female"),
        ("O", "Others")
    ]

    COURSE_CHOICES = [
        ("PYFS", "Python fullstack"),
        ("JAFS", "Java fullstack"),
        ("MERN", "Mern stack")
    ]
    
    name = models.CharField(max_length=100)

    age = models.IntegerField(
        validators=[
            MinValueValidator(18),
            MaxValueValidator(60)
        ]
    )

    email = models.EmailField()
    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES
    )
    date_of_birth = models.DateField(blank=True,null=True)

    course = models.CharField(
        max_length=4,
        choices=COURSE_CHOICES
        )

    profile_image = models.ImageField(upload_to='student_images/',blank=True,null=True)

    department = models.ForeignKey(
        'Department',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='students'
    )

    subjects = models.ManyToManyField(
        'Subject',
         related_name='students'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Student"
        verbose_name_plural = "Students"
        ordering = ["name"]

class StudentProfile(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    address = models.CharField(max_length=200)
    phone_num = models.CharField(max_length=15)

    def __str__(self):
        return self.student.name

class Department(models.Model):
    
    name = models.CharField(max_length=100,unique=True)
    
    def __str__(self):
        return self.name

class Subject(models.Model):
    
    name = models.CharField(max_length=20)

    def __str__(self):
        return self.name