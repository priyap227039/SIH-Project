from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from APP.models import *
import random


def home(request):
    if "email" in request.session.keys():
        user = (User.objects.filter(email=request.session["email"])).first()
        request.session["language"] = user.language
        if request.session["role"] == "Student":
            classes = Classes.objects.filter(classTh=user.classTh)
            context = {"user": user, "classes": classes}
            return render(request, "studentDashboardSection.html", context)
        return render(request, "teacherDashboardSection.html", {"user": user})
    return render(request, "welcome.html")


def studentLearning(request):
    if "email" in request.session.keys():
        classId = request.GET["classId"]
        classes = Classes.objects.get(ClassesId=classId)
        user = (User.objects.filter(email=request.session["email"])).first()
        if request.session["role"] == "Student":
            context = {"user": user, "class": classes}
            return render(request, "studentLearning.html", context)
        return render(request, "teacherDashboardSection.html", {"user": user})
    return render(request, "welcome.html")


def welcome(request):
    if "email" in request.session.keys():
        return home(request)
    return render(request, "welcome.html")


def uploadClasses(request):
    if "email" not in request.session.keys():
        return render(request, "welcome.html")
    if request.method == "POST":
        classes = Classes()
        classes.title = request.POST["title"]
        classes.filePdf = request.FILES["filePdf"]
        classes.video = request.FILES["video"]
        classes.description = request.POST["description"]
        classes.subject = request.POST["subject"]
        classes.classTh = request.POST["class"]
        classes.language = request.POST["language"]
        classes.save()
        return home(request)
    return home(request)


def MathMasterChallenge(request):
    if "email" not in request.session.keys():
        return render(request, "welcome.html")
    return render(request, "MathMasterChallenge.html")


def ScienceQuizBowl(request):
    if "email" not in request.session.keys():
        return render(request, "welcome.html")
    return render(request, "ScienceQuizBowl.html")


def vacabalary(request):
    if "email" not in request.session.keys():
        return render(request, "welcome.html")
    return render(request, "vacabalary.html")


def studentTest(request):
    if "email" not in request.session.keys():
        return render(request, "welcome.html")
    else:
        user = User.objects.filter(email=request.session["email"])
        classth = user.first().classTh
        question_pool = list(TestQuestions.objects.filter(classTh=classth))
        random.shuffle(question_pool)
        questions_list = question_pool
        context = {
            "questions": questions_list,
        }
        return render(request, "studentTest.html", context)


def logic(request):
    if "email" not in request.session.keys():
        return render(request, "welcome.html")
    return render(request, "logic.html")


def gamificationUpload(request):
    if "email" not in request.session.keys():
        return render(request, "welcome.html")
    if request.method == "POST":
        classes = Classes()
        classes.title = request.POST["title"]
        classes.filePdf = request.FILES["filePdf"]
        classes.video = request.FILES["video"]
        classes.description = request.POST["description"]
        classes.subject = request.POST["subject"]
        classes.classTh = request.POST["class"]
        classes.language = request.POST["language"]
        classes.save()
        return home(request)
    return render(request, "gamificationUpload.html")


def setTestQuestions(request):
    if "email" not in request.session.keys():
        return render(request, "welcome.html")
    if request.method == "POST":
        testQuestion = TestQuestions()
        testQuestion.subject = request.POST["subject"]
        testQuestion.classTh = request.POST["class"]
        testQuestion.leasson = request.POST["lesson"]
        testQuestion.question = request.POST["question"]
        testQuestion.optionA = request.POST["optionA"]
        testQuestion.optionB = request.POST["optionB"]
        testQuestion.optionC = request.POST["optionC"]
        testQuestion.optionD = request.POST["optionD"]
        testQuestion.currOption = request.POST["currOption"]
        testQuestion.save()
    return render(request, "setTestQuestions.html")


def calculateTestResult(request):
    if "email" not in request.session.keys():
        res = HttpResponseRedirect("login")
    else:
        total_attempt = 0
        total_right = 0
        total_wrong = 0
        qid_list = []
        for k in request.POST:
            if k.startswith("qno"):
                qid_list.append(int(request.POST[k]))
        for n in qid_list:
            question = TestQuestions.objects.get(testQuestionsId=n)
            try:
                if question.ans == request.POST["q" + str(n)]:
                    total_right += 1
                else:
                    total_wrong += 1
                total_attempt += 1
            except:
                pass
        points = round((total_right) / len(qid_list) * 100, 2)
        # store result in result table
        result = Result()
        result.email = User.objects.get(email=request.session["email"])
        result.classTh = question.classTh
        result.subName = question.subject
        result.chapter = question.leasson
        result.attempt = total_attempt
        result.right = total_right
        result.worng = total_wrong
        result.points = round(points, 2)
        result.save()
        result = Result.objects.filter(
            resultid=Result.objects.latest("resultid").resultid,
            email=request.session["email"],
        )
        context = {
            "result": result,
        }
        res = render(request, "testResult.html", context)
    return res


def login(request):
    if "email" in request.session.keys():
        return home(request)
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]
        user = User.objects.filter(email=email, password=password)
        if len(user) == 0:
            loginError = "Invalid Username or password"
            return render(request, "login.html", {"loginerror": loginError})
        else:
            request.session["email"] = user.first().email
            request.session["name"] = user.first().name
            request.session["role"] = user.first().role
            request.session["language"] = user.first().language
            return home(request)
    return render(request, "login.html")


def register(request):
    if "email" in request.session.keys():
        return home(request)
    if request.method == "POST":
        if request.POST["password"] == request.POST["conPassword"]:
            email = request.POST["email"]
            if len(User.objects.filter(email=email)):
                return render(
                    request,
                    "registerPage.html",
                    {"userStatus": "Opp's Email allready registered!"},
                )
            else:
                user = User()
                user.email = email
                try:
                    user.role = request.POST["role"]
                    user.password = request.POST["password"]
                    user.name = request.POST["name"]
                    user.mobile = request.POST["mobile"]
                    user.classTh = request.POST["class"]
                    user.fatherName = request.POST["fatherName"]
                    user.fatherMobile = request.POST["fatherMobile"]
                    user.gender = request.POST["gender"]
                    user.teacherSubject = request.POST["priSubject"]
                    user.save()
                except:
                    try:
                        user.role = request.POST["role"]
                        user.name = request.POST["name"]
                        user.password = request.POST["password"]
                        user.mobile = request.POST["mobile"]
                        user.classTh = 0
                        user.fatherName = request.POST["fatherName"]
                        user.fatherMobile = 0
                        user.teacherSubject = request.POST["priSubject"]
                        user.save()
                    except:
                        return render(
                            request,
                            "registerPage.html",
                            {"userStatus": "Opp's something went wrong!"},
                        )
                return render(request, "login.html")
        else:
            return render(
                request,
                "registerPage.html",
                {"userStatus": "Opp's both password's did't not match!"},
            )
    return render(request, "registerPage.html")


def logout(request):
    if "name" in request.session.keys():
        del request.session["email"]
        del request.session["name"]
        del request.session["role"]
        del request.session["language"]
    return render(request, "login.html")
