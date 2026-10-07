import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Create or update Django superuser from environment variables"

    def handle(self, *args, **options):
        username = os.environ.get("DJANGO_ADMIN_USERNAME")
        email = os.environ.get("DJANGO_ADMIN_EMAIL", "")
        password = os.environ.get("DJANGO_ADMIN_PASSWORD")

        if not username or not password:
            raise CommandError(
                "DJANGO_ADMIN_USERNAME and DJANGO_ADMIN_PASSWORD are required"
            )

        User = get_user_model()

        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "email": email,
                "is_staff": True,
                "is_superuser": True,
            },
        )

        user.email = email or user.email
        user.is_staff = True
        user.is_superuser = True

        if created:
            user.set_password(password)

        user.save()

        status = "created" if created else "already exists"
        self.stdout.write(
            self.style.SUCCESS(
                f"Superuser {status}: {username}"
            )
        )