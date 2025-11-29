"""
URL configuration for innospark project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.home,name='home'),
    path('login/',views.login,name='login'),
    path('user_registration/',views.user_registration,name='user_registration'),
    path('admin_home/',views.admin_home,name='admin_home'),
    path('investor_home/',views.investor_home,name='investor_home'),
    path('user_home/',views.user_home,name='user_home'),
    path('admin_verify_investors/',views.admin_verify_investors,name='admin_verify_investors'),
    path('admin_view_post/',views.admin_view_post,name='admin_view_post'),
    path('admin_view_complaint/', views.admin_view_complaint, name='admin_view_complaint'),
    path('admin_view_feedbacks/',views.admin_view_feedbacks,name='admin_view_feedbacks'),
    path('investor_post_startup_journey/',views.investor_post_startup_journey,name='investor_post_startup_journey'),
    path('investor_view_startup_ideas/',views.investor_view_startup_ideas,name='investor_view_startup_ideas'),
    path('investor_view_approved_request/',views.investor_view_approved_request,name='investor_view_approved_request'),
    path('investor_chat_with_user/',views.investor_chat_with_user,name='investor_chat_with_user'),
    path('investor_send_complaints/',views.investor_send_complaints,name='investor_send_complaints'),
    path('user_post_startup_ideas/',views.user_post_startup_ideas,name='user_post_startup_ideas'),
    path('user_send_complaints/',views.user_send_complaints,name='user_send_complaints'),
    path('user_submit_feedback/',views.user_submit_feedback,name='user_submit_feedback'),
    path('user_view_approved_investors/',views.user_view_approved_investors,name='user_view_approved_investors'),
    path('user_chat_with_investors/', views.user_chat_with_investors, name='user_chat_with_investors'),
    path('user_view_startup_journey/',views.user_view_startup_journey,name='user_view_startup_journey'),
    path('user_view_proposal/',views.user_view_proposal,name='user_view_proposal')
]