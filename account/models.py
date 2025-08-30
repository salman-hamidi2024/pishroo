from django.contrib.auth.models import AbstractUser, BaseUserManager
from django_resized import ResizedImageField
from django.db import models

class CustomUserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, username, password=None, **extra_fields):
        if not username:
            raise ValueError("Username باید ست شود")
        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser باید is_staff=True باشد')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser باید is_superuser=True باشد')
        return self.create_user(username, password, **extra_fields)



class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    profile_image = ResizedImageField(size=[250, 250], upload_to='profiles/', blank=True, null=True)


    objects = CustomUserManager()  # این خط خیلی مهمه!
