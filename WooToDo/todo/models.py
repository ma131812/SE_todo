from django.db import models

class TaskModel(models.Model):
    class Priority(models.TextChoices):
        LOW = "low", "Low"
        MEDIUM = "medium", "Medium"
        HIGH = "high", "High"

    priority=models.CharField(max_length=6,choices=Priority.choices,default=Priority.MEDIUM)
    title=models.CharField(max_length=150,blank=False,null=False)
    discription=models.TextField(null=True,blank=True)
    created_time=models.DateTimeField(auto_now_add=True)
    update_time=models.DateTimeField(auto_now=True)
    is_done=models.BooleanField(default=False,blank=True)
    user=models.ForeignKey("authentication.User",on_delete=models.CASCADE,related_name="tasks")
    
    class Meta:
        indexes=[models.Index(fields=['update_time'])]
        ordering=["update_time"]