from django.db import models

class Snippet(models.Model):
    code = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)