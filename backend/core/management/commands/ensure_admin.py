from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from decouple import config


class Command(BaseCommand):
    help = "Create the admin superuser if it does not exist (password from DJANGO_ADMIN_PASSWORD, admin in dev)"

    def handle(self, *args, **options):
        username = "admin"
        if User.objects.filter(username=username).exists():
            self.stdout.write(f'Superuser "{username}" already exists')
            return

        User.objects.create_superuser(
            username=username,
            email="admin@stockmind.local",
            password=config("DJANGO_ADMIN_PASSWORD", default="admin"),
        )
        self.stdout.write(self.style.SUCCESS(f'Superuser "{username}" created'))
