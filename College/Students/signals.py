from .models import Student
from django.db.models.signals import post_save
from django.dispatch import receiver,Signal

@receiver(post_save,sender=Student)
def student_saving(sender,created,instance,**kwargs):
    if created:
        print("student created",instance.name)
    else:
        print("student updated:",instance.name)

student_registered = Signal()
@receiver(student_registered)

def student_notification(sender,**kwargs):
    print("student registered")
    
    