from django.urls import path
from .views import NoteView , NoteDetailView

urlpatterns = [
    path('notes/', NoteView.as_view(), name='notes-list-create'),
    path('notes/<int:pk>/', NoteDetailView.as_view(), name='note_detail'),

]
