from django.core.management.base import BaseCommand
from journal.models import Category


class Command(BaseCommand):
    help = "Create default Nature Journal categories"

    def handle(self, *args, **kwargs):

        categories = [
            {
                "name": "Forest",
                "description": "Explore forests, trees and green landscapes."
            },
            {
                "name": "Wildlife",
                "description": "Discover animals and their natural habitats."
            },
            {
                "name": "Mountains",
                "description": "Explore mountains and beautiful landscapes."
            },
            {
                "name": "Flowers",
                "description": "Discover flowers and the beauty of nature."
            },
            {
                "name": "Waterfalls",
                "description": "Explore waterfalls, rivers and streams."
            },
        ]

        for item in categories:
            category, created = Category.objects.get_or_create(
                name=item["name"],
                defaults={
                    "description": item["description"]
                }
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Created category: {category.name}"
                    )
                )
            else:
                self.stdout.write(
                    f"Already exists: {category.name}"
                )

        self.stdout.write(
            self.style.SUCCESS("Nature categories setup completed!")
        )