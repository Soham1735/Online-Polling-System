from django.db import models
from django.utils import timezone

class Poll(models.Model):
    question=models.CharField(max_length=255)
    created_at=models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.question

class Choice(models.Model):
    poll=models.ForeignKey(Poll,related_name='choices',on_delete=models.CASCADE)
    text=models.CharField(max_length=200)
    votes=models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.text} ({self.votes})"

class Vote(models.Model):
    poll=models.ForeignKey(Poll,on_delete=models.CASCADE)
    choice=models.ForeignKey(Choice,on_delete=models.CASCADE)
    ip_address=models.GenericIPAddressField()
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together=('poll','ip_address')

    def __str__(self):
        return f"Vote poll={self.poll.id} ip={self.ip_address}"





# Create your models here.
