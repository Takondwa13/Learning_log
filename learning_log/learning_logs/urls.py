"""Defines URLs for learning_logs"""

from django.urls import path, re_path

from . import views

app_name = 'learning_logs'

urlpatterns = [
    #for the home page
    path('', views.index, name='index'),
    re_path('^topics/$', views.topics, name='topics'),
    #detail page for a single topic
    path('topics/int:<topic_id>/', views.topic, name='topic'),
    #page for adding a new topic
    re_path('^new_topic/$', views.new_topic, name='new_topic'),
    #page for adding new entries
    path('new_entry/int:<topic_id>/', views.new_entry, name='new_entry'),
]