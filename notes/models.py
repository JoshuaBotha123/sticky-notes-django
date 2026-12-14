from django.db import models


class Note(models.Model):
    """A single sticky note with a title and content."""

    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title