from django.db import models
from django.contrib.auth.models import AbstractUser

# -------------------------
# Custom User Model
# -------------------------
class User(AbstractUser):
    USER_TYPES = (
        ('reader', 'Reader'),
        ('writer', 'Writer'),
    )
    usertype = models.CharField(max_length=10, choices=USER_TYPES, default='reader')

    def __str__(self):
        return self.username

# -------------------------
# Blog Model
# -------------------------
class Blog(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    image = models.ImageField(upload_to="blogs/")  # make sure MEDIA_ROOT is configured
    added_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title

# -------------------------
# Comment Model
# -------------------------
class Comment(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # link to custom User
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.blog.title}"
