from django.db import models
from django.conf import settings

class Status(models.IntegerChoices):
    pending=1,'قيد الانتظار'
    progress=2,'قيد التنفيذ'
    completed=3,'مكتملة'



class Task(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    due_date=models.DateTimeField(null=True, blank=True)
    status=models.IntegerField(default=Status.pending,choices=Status.choices)
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,null=True,related_name='tasks')

    def __str__(self):
        return self.title

