from django.core.management.base import BaseCommand

from apps.catalog.management.commands.seed_data import ensure_missing_product_images


class Command(BaseCommand):
    help = 'Add generated cover and gallery images to products that are missing them'

    def handle(self, *args, **kwargs):
        updated_count = ensure_missing_product_images()
        self.stdout.write(
            self.style.SUCCESS(f"Added images to {updated_count} products.")
        )
