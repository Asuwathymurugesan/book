from django.db import models

# Create your models here.
class cart(models.Model):
    book_name=models.CharField(max_length=300)
    book_price=models.IntegerField()
    total_books=models.IntegerField()
     
    def __str__(self):
        return self.book_name
    
    