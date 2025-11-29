from django.shortcuts import render,redirect
from django.contrib.auth.models import User,Group
from django.contrib import messages
from myapp.models import *


def home(request):
    return render(request,'home.html')


def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        print(username,password)
        if user is not None:
            auth_login(request, user)
            request.session['user_id'] = user.id

            if user.groups.filter(name='admin').exists():
                return redirect('adminhome')

            elif user.groups.filter(name='doctor').exists():
                doctor = Doctor.objects.get(USER=user)
                request.session['doctor_id'] = doctor.id
                return redirect('doctorhome')


            elif user.groups.filter(name='trainer').exists():
                trainers = Trainer.objects.get(USER=user)
                request.session['trainer_id'] = trainers.id

                if trainers.status=='approved':
                    return redirect('trainerhome')
                else:
                    messages.error(request,'your request is pending approval')
                    return redirect('login')

        else:
            messages.error(request, "invalid username or password")
            return redirect('login')


    return render(request,'login.html')




def user_registration(request):
    if request.method=='POST':
        name=request.POST['name']
        email=request.POST['email']
        phone=request.POST['phone']
        dob=request.POST['dob']
        age=request.POST['age']
        address=request.POST['address']
        place=request.POST['place']
        gender=request.POST['gender']
        profile=request.FILES['profile']
        proof=request.FILES['proof']
        username=request.POST['username']
        password=request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request,'username already exists')
            return redirect('user_registration')

        user=User.objects.create_user(username=username,password=password)
        user.save()

        group=Group.objects.get(name='user')
        user.groups.add(group)

        Userprofile.objects.create(USER=user,name=name,place=place,email=email,phone=phone,profile=profile,
             proof=proof,status='pending',dob=dob,age=age,address=address,gender=gender)

        messages.success(request,'registration successfull')
        return redirect('login')

    return render(request,'user_registration.html')




def admin_home(request):
    return render(request,'admin_home.html')
def investor_home(request):
    return render(request,'investor_home.html')
def user_home(request):
    return render(request,'user_home.html')
def admin_verify_investors(request):
    return render(request,'admin_verify_investors.html')
def admin_view_post(request):
    return render(request,'admin_view_post.html')
def admin_view_complaint(request):
    return render(request,'admin_view_complaint.html')
def admin_view_feedbacks(request):
    return render(request,'admin_view_feedbacks.html')
def investor_post_startup_journey(request):
    return render(request, 'investor_post_startup_journey.html')
def investor_view_startup_ideas(request):
    return render(request,'investor_view_startup_ideas.html')
def investor_view_approved_request(request):
    return render(request,'investor_view_approved_request.html')
def investor_chat_with_user(request):
    return render(request,'investor_chat_with_user.html')
def investor_send_complaints(request):
    return render(request,'investor_send_complaints.html')
def user_post_startup_ideas(request):
    return render(request,'user_post_startup_ideas.html')
def user_chat_with_investors(request):
    return render(request,'user_chat_with_investors.html')
def user_view_proposal(request):
    return render(request,'user_view_proposal.html')
def user_view_startup_journey(request):
    return render(request,'user_view_startup_journey.html')
def user_submit_feedback(request):
    return render(request,'user_submit_feedback.html')
def user_send_complaints(request):
    return render(request,'user_send_complaints.html')
def user_view_approved_investors(request):
    return render(request,'user_view_approved_investors.html')