from django.core.management.base import BaseCommand
from django.db import transaction

from voting_app.models import Movie, Series


class Command(BaseCommand):
    help = 'Add a small fictional movie and series catalog for local testing.'

    @transaction.atomic
    def handle(self, *args, **options):
        created = 0
        catalog = (
            (Movie, ['Borrowed Time', 'Midnight Atlas']),
            (Series, ['Harbor Files', 'The Last Relay']),
        )
        for model, names in catalog:
            for name in names:
                if not model.objects.filter(name=name).exists():
                    model.objects.create(name=name)
                    created += 1

        self.stdout.write(f'Added {created} demo titles.')
