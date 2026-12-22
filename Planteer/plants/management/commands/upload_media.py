from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Upload the images in the media folder to the storage."

    def handle(self, *args, **options):
        media = Path(settings.MEDIA_ROOT)

        for path in media.rglob("*"):
            name = path.relative_to(media).as_posix()

            if path.is_file() and not default_storage.exists(name):
                with path.open("rb") as file:
                    default_storage.save(name, File(file))
                self.stdout.write(f"Uploaded {name}")
