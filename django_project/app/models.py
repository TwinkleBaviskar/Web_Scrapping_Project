from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=200, unique=True)
    profile_url = models.URLField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Quote(models.Model):
    text = models.TextField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='quotes')
    tags = models.TextField(blank=True)

    def __str__(self):
        return f"{self.text[:50]}..."

    def get_tags_list(self):
        """Convert comma-separated tags to list"""
        return [tag.strip() for tag in self.tags.split(',')] if self.tags else []

    class Meta:
        ordering = ['author__name']