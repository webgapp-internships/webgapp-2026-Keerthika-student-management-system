from django.urls import path
from.import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns=[
    path('',views.index,name='index'),
    path('about/', views.about,name='about'),
    path('contact/', views.contact,name='contact'),
    path('services/', views.services,name='services'),
    path('table/', views.table,name='table'),
    path('test/', views.test,name='test'),
     path('food/', views.food,name='food'),
     path('tag/', views.tag,name='tag'),



]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
