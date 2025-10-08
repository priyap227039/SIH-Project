from django.db import models


class User(models.Model):
    email = models.CharField(primary_key=True, max_length=30)
    role = models.CharField(null=True, max_length=10)
    password = models.CharField(null=True, max_length=20)
    name = models.CharField(null=True, max_length=30)
    mobile = models.IntegerField(null=True)
    classTh = models.IntegerField(default=0)
    fatherName = models.CharField(null=True, max_length=30)
    fatherMobile = models.IntegerField(default=0)
    gender = models.CharField(null=True, max_length=10)
    teacherSubject = models.CharField(null=True, max_length=30)
    language = models.CharField(default="English", max_length=30)

    def __str__(self):
        return str(self.email)


class Result(models.Model):
    resultid = models.BigAutoField(primary_key=True, auto_created=True)
    email = models.ForeignKey(User, on_delete=models.CASCADE)
    chapter = models.TextField(default=0)
    classTh = models.CharField(default="P", max_length=30)
    subName = models.CharField(default="P", max_length=30)
    date = models.DateField(auto_now=True)
    attempt = models.IntegerField()
    right = models.IntegerField()
    worng = models.IntegerField()
    points = models.FloatField()

    def __str__(self):
        return self.email.email


class Progress(models.Model):
    ProgressId = models.BigAutoField(primary_key=True, auto_created=True)
    email = models.ForeignKey(User, on_delete=models.CASCADE)
    math = models.FloatField()
    science = models.FloatField()
    socialScience = models.FloatField()
    GK = models.FloatField()
    English = models.FloatField()
    Hindi = models.FloatField()
    punjabi = models.FloatField()

    def __str__(self):
        return self.email.email


class Classes(models.Model):
    ClassesId = models.BigAutoField(primary_key=True, auto_created=True)
    title = models.CharField(null=True, max_length=100)
    filePdf = models.FileField(upload_to="media/", null=True, default=None)
    video = models.FileField(upload_to="media/", null=True, default=None)
    description = models.CharField(null=True, max_length=200)
    subject = models.CharField(null=True, max_length=30)
    classTh = models.IntegerField()
    leasson = models.IntegerField(default=2)
    language = models.CharField(null=True, max_length=30)

    def __str__(self):
        return self.title


class TestQuestions(models.Model):
    testQuestionsId = models.BigAutoField(primary_key=True, auto_created=True)
    subject = models.CharField(null=True, max_length=30)
    classTh = models.IntegerField()
    leasson = models.IntegerField()
    question = models.CharField(null=True, max_length=200)
    optionA = models.CharField(null=True, max_length=100)
    optionB = models.CharField(null=True, max_length=100)
    optionC = models.CharField(null=True, max_length=100)
    optionD = models.CharField(null=True, max_length=100)
    currOption = models.CharField(null=True, max_length=5)

    def __str__(self):
        return str(self.classTh)
