# import serializer from rest_framework
from rest_framework import serializers

# import model from models.py
from django.contrib.auth.models import User

# Create a model serializer
class UsersSerializer(serializers.ModelSerializer):
  # specify model and fields
  class Meta:
    model = User
    fields = ('id', 'username', 'email')