from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.home, name='home'),
    path('about/',views.about, name='about'),
    path('contact/',views.contact, name='contact'),
    path('register/',views.register, name='register'),
    path('login/',views.login, name='login'),
    path('students/',views.students, name='students'),

    path('edit/<int:id>/',views.edit, name='edit'),
    path('view/<int:id>/',views.view, name='view'),
   path('delete/<int:id>/', views.delete, name='delete'),

]
