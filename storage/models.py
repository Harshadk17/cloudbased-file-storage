from django.db import models
from django.contrib.auth.models import User
import uuid


class File(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # owner
    file_name = models.CharField(max_length=255)
    file_url = models.TextField()
    file_size = models.IntegerField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file_name


# 🔥 NEW MODEL (IMPORTANT)
class SharedFile(models.Model):
    file = models.ForeignKey(File, on_delete=models.CASCADE)
    shared_with = models.ForeignKey(User, on_delete=models.CASCADE)
    shared_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.file.file_name} -> {self.shared_with.username}"


# (Keep this if you want expiring links later)
class SharedLink(models.Model):
    file = models.ForeignKey(File, on_delete=models.CASCADE)
    token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    expires_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.token)