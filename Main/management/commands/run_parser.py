from django.core.management.base import BaseCommand
from django.db import connection
import subprocess
import os
import sys


class Command(BaseCommand):
    help = 'Запускает парсер телефонов'

    def handle(self, *args, **options):
        self.stdout.write('🔄 Запуск парсера...')

        # Путь к парсеру
        parser_path = os.path.join(
            os.path.dirname(__file__),
            '..', '..', 'parser', 'pet_project_phone', 'pet_project_phone.py'
        )

        try:
            result = subprocess.run(
                [sys.executable, parser_path],
                capture_output=True,
                text=True,
                timeout=300
            )

            if result.stdout:
                self.stdout.write(result.stdout)
            if result.stderr:
                self.stderr.write(result.stderr)

            self.stdout.write(self.style.SUCCESS('✅ Парсер завершен'))

        except Exception as e:
            self.stderr.write(self.style.ERROR(f'❌ Ошибка: {e}'))