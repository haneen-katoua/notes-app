from django.shortcuts import render
from rest_framework import generics ,status
from rest_framework.response import Response
from rest_framework.exceptions import NotFound
from .models import Note
from .serializers import NoteSerializer



class NoteView(generics.ListCreateAPIView):
    
     """
    Notes List/Create API

    GET:
        - Description: Fetch all notes, ordered by creation date (latest first)
        - Returns: JSON list of notes
        - Status Codes: 200 OK

    POST:
        - Description: Create a new note
        - Request body (JSON):
            {
                "title": "Note title",
                "content": "Note content"
            }
        - Returns: JSON of created note
        - Status Codes: 201 Created, 400 Bad Request if data invalid
        - Business Logic: Validates required fields before saving
    """
     queryset = Note.objects.all().order_by('-created_at')
     serializer_class = NoteSerializer


class NoteDetailView(generics.RetrieveUpdateDestroyAPIView):
    
    """
    Note Detail API

    GET:
        - Description: Retrieve a single note by ID
        - URL Param: pk (note ID)
        - Returns: JSON of note
        - Status Codes: 200 OK, 404 Not Found if note does not exist

    PUT:
        - Description: Update a note completely by ID
        - URL Param: pk
        - Request body (JSON):
            {
                "title": "Updated title",
                "content": "Updated content"
            }
        - Returns: JSON of updated note
        - Status Codes: 200 OK, 400 Bad Request if data invalid
        - Business Logic: Replaces all fields of the note

    PATCH:
        - Description: Partially update a note by ID
        - URL Param: pk
        - Request body (JSON): Only fields to update
        - Returns: JSON of updated note
        - Status Codes: 200 OK, 400 Bad Request if data invalid

    DELETE:
        - Description: Delete a note by ID
        - URL Param: pk
        - Returns: Message JSON {"message": "Note deleted"}
        - Status Codes: 204 No Content, 404 Not Found if note does not exist
        - Business Logic: Removes the note from database
    """
    queryset = Note.objects.all()
    serializer_class = NoteSerializer

    def get_object(self):
        try:
            return Note.objects.get(pk=self.kwargs["pk"])
        except Note.DoesNotExist:
            raise NotFound(detail={"error": "Note not found"}, code=status.HTTP_404_NOT_FOUND)

    def delete(self, request, *args, **kwargs):
        note = self.get_object()
        note.delete()
        return Response({"message": "Note deleted"}, status=status.HTTP_204_NO_CONTENT)