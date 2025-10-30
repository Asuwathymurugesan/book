from django.db import models

# Create your models here.
class User(models.Model):
    authorname=models.CharField(max_length=250)
    bookssummary=models.CharField(max_length=200)
    bookjournal=models.CharField(max_length=190)
    bookname=models.CharField(max_length=380)

    def __str__(self):
        return self.bookname