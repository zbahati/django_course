from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name="contact"),
    path('add_skills/', views.add_skill, name="add_skills"),
    path('edit_skill/<int:id>/',views.edit_skill, name="edit_skill" ),
    path('add_language/', views.add_languange, name="add_languange"),
    path('edit_language/<int:id>/', views.edit_language, name="edit_language"),
    path('delete_language/<int:id>/', views.delete_language, name="delete_language"),
    path('delete_skill/<int:id>/', views.delete_skill, name="delete_skill")
]
