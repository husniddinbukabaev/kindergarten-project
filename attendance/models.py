from django.db import models
from users.models import Child  

class Attendance(models.Model):
    child = models.ForeignKey(Child, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=[('Present', 'Keldi'), ('Absent', 'Kelmagan')])

    def __str__(self):
        return f"{self.child.full_name} - {self.date} - {self.status}"
