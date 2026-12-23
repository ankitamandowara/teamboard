import secrets

from django.contrib.auth.models import User
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from .models import Company


@receiver(pre_save, sender=User)
def mark_new_user(sender, instance, **kwargs):
    # Django sets _state.adding to False before post_save runs,
    # so it has to be read here, before the row is saved.
    instance._is_new = instance._state.adding


@receiver(post_save, sender=User)
def create_company_profile(sender, instance, raw=False, **kwargs):
    if raw or not getattr(instance, "_is_new", False):
        return
    Company.objects.create(
        user=instance,
        company_name=instance.email,  # overwritten by the register view
        api_key=secrets.token_urlsafe(32),
    )
