from django.urls import path
from APP.views import *


app_name = "APP"

urlpatterns = [
    path("", welcome, name="welcome"),
    path("login", login, name="login"),
    path("register", register, name="register"),
    path("studentLearning", studentLearning, name="studentLearning"),
    
    path("MathMasterChallenge", MathMasterChallenge, name="MathMasterChallenge"),
    path("setTestQuestions", setTestQuestions, name="setTestQuestions"),
    path("calculateTestResult", calculateTestResult, name="calculateTestResult"),
    path("studentTest", studentTest, name="studentTest"),
    path("ScienceQuizBowl", ScienceQuizBowl, name="ScienceQuizBowl"),
    path("vacabalary", vacabalary, name="vacabalary"),
    path("logic", logic, name="logic"),
    
    path("uploadClasses", uploadClasses, name="uploadClasses"),
    path("gamificationUpload", gamificationUpload, name="gamificationUpload"),
    path("logout", logout, name="logout"),
]
