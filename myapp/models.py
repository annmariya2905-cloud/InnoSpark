from django.db import models
from django.contrib.auth.models import User




class Userprofile(models.Model):
    USER=models.OneToOneField(User,on_delete=models.CASCADE)
    name= models.CharField(max_length=255)
    gender= models.CharField(max_length=255)
    email= models.CharField(max_length=255)
    address= models.CharField(max_length=255)
    place= models.CharField(max_length=255)
    age= models.CharField(max_length=255)
    phone= models.CharField(max_length=255)
    photo=models.FileField(upload_to='uploads/')
    adhar_proof=models.FileField(upload_to='uploads/')
class Investor(models.Model):
    USER=models.OneToOneField(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    place = models.CharField(max_length=255)
    age = models.CharField(max_length=255)
    phone = models.CharField(max_length=255)
    photo = models.FileField(upload_to='uploads')
    proof = models.FileField(upload_to='uploads')
    status = models.CharField(max_length=255,default='pending')
class Post(models.Model):
    USERPROFILE=models.ForeignKey(Userprofile,on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    file = models.FileField(upload_to='uploads')
    date = models.CharField(max_length=255)
    time = models.CharField(max_length=255)
    status = models.CharField(max_length=255,default='pending')
class Startupjourney(models.Model):
    INVESTOR=models.ForeignKey(Investor,on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    content = models.CharField(max_length=255)
    photo = models.FileField(upload_to='uploads')
    date= models.CharField(max_length=255)
    time= models.CharField(max_length=255)
class Startuprequest(models.Model):
    POST=models.ForeignKey(Post,on_delete=models.CASCADE)
    FROM=models.ForeignKey(Investor,on_delete=models.CASCADE)
    TO=models.ForeignKey(Userprofile,on_delete=models.CASCADE)
    proposal_description = models.CharField(max_length=255)
    date = models.CharField(max_length=255)
    time = models.CharField(max_length=255)
    status = models.CharField(max_length=255,default='pending')
class Feedback(models.Model):
    USERPROFILE = models.ForeignKey(Userprofile, on_delete=models.CASCADE)
    message = models.CharField(max_length=255)
    date = models.CharField(max_length=255)
class Complaint(models.Model):
    USER= models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.CharField(max_length=255)
    date= models.CharField(max_length=255)
    replieddate= models.CharField(max_length=255)
    reply=models.CharField(max_length=255)

class Chat(models.Model):
    SENDER_ID =models.ForeignKey(User, on_delete=models.CASCADE,related_name='sender')
    RECEIVER_ID =models.ForeignKey(User, on_delete=models.CASCADE,related_name='recevier')
    message = models.CharField(max_length=255)
    date_time = models.CharField(max_length=255)






