from django.db import models

# Create your models here.

class Topic(models.Model):
    """A topic a user is learning about"""
    
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """return string representation of the model"""
        return self.text
    

class Entry(models.Model):
    """something learned about a topic"""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.CharField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """return string representation of model"""
        return self.text[:50] + '...'