from django.conf import settings
from django.conf.urls.static import static
from django.urls import path 
from . import views

urlpatterns=[
    path('',views.home,name='home'), # '' home page url
    path('form/',views.addstudentform,  name='addstudentform'), #'form' use for subpages
    path('display/',views.displaystudentform,  name='displaystudentform'),
    path('delete/<int:rollno>/',views.deletestudent,  name='deletestudent'),
    path('edit/<int:rollno>/',views.editstudent,  name='editstudent'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)