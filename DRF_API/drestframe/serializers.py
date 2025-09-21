from rest_framework import serializers
from .models import Book

class Bookserializers(serializers.ModelSerializer):
    class meta:
        model = Book
        fields = '__all__' 
        