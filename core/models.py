from djongo import models

class Message(models.Model):
    text = models.CharField(max_length=100)

    def __str__(self):
        return self.text
