from django.contrib import admin
from APP.models import User, Progress, Result, Classes, TestQuestions

admin.site.register(User)
admin.site.register(Result)
admin.site.register(Progress)
admin.site.register(Classes)
admin.site.register(TestQuestions)
