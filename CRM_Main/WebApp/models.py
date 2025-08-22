from django.db import models
from django.contrib.auth.models import User

# category model
class category(models.Model):
    name          = models.CharField(max_length=250)
    creat_at      = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# client model
class record(models.Model):
    first_name    = models.CharField(max_length=250)
    last_name     = models.CharField(max_length=250)
    category      = models.ForeignKey(category, on_delete=models.CASCADE)
    phone         = models.IntegerField()
    tall          = models.IntegerField()
    weight        = models.IntegerField()
    address       = models.CharField(max_length=300)
    created_at    = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    
    def __str__(self):
        return self.first_name + ' ' + self.last_name
    class Meta:
        ordering = ['-created_at']


