from .models import *
from django.contrib.auth.models import User
import uuid as uuid_lib
import string
import secrets

def get_settings():
  options = Option.objects.first()
  return options

def generate_unique_username(first_name, last_name):
  """
  Generate a unique username from first and last names.
  If the base username exists, append a numeric suffix.
  
  Args:
    first_name (str): User's first name
    last_name (str): User's last name
  
  Returns:
    str: A unique username
  """
  if not first_name or not last_name:
    return str(uuid_lib.uuid4())[:8]
  
  base_username = f"{first_name.lower()}{last_name.lower()}"
  
  if not User.objects.filter(username=base_username).exists():
    return base_username
  
  counter = 1
  while User.objects.filter(username=f"{base_username}{counter}").exists():
    counter += 1
  
  return f"{base_username}{counter}"

def generate_random_password(length=12):
  """
  Generate a random password with uppercase, lowercase, digits, and special characters.
  
  Args:
    length (int): Length of the password (default: 12)
  
  Returns:
    str: A random password
  """
  characters = string.ascii_letters + string.digits + string.punctuation
  password = ''.join(secrets.choice(characters) for _ in range(length))
  return password