from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile, Address, Spouse, EmergencyPerson, Characteristic

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
  if created:
    Profile.objects.create(user=instance)
    Address.objects.create(user=instance)
    Spouse.objects.create(user=instance)
    EmergencyPerson.objects.create(user=instance)
    Characteristic.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_profile(sender, instance, **kwargs):
  instance.profile.save()
  instance.address.save()
  instance.spouse.save()
  instance.emergencyperson.save()
  instance.characteristic.save()