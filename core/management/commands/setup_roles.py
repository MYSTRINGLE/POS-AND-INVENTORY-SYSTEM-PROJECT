from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group


class Command(BaseCommand):
    help = "Creates default Admin, Manager, and Cashier groups"

    def handle(self, *args, **options):
        roles = ["Admin", "Manager", "Cashier"]
        for role_name in roles:
            group, created = Group.objects.get_or_create(name=role_name)
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created group: {role_name}"))
            else:
                self.stdout.write(f"Group already exists: {role_name}")

        self.stdout.write(self.style.SUCCESS("4.4 Roles setup complete."))
