from django.shortcuts import render
from django.http import JsonResponse, StreamingHttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.management import call_command
import json
import time
import threading
import subprocess
import os
import sys
from .models import Phons

# Create your views here.
def Main_page(request):
    # Django сам знает, где искать данные — через настройки DATABASES
    phones = Phons.objects.all()
    return render(request, 'main_page.html', {'phones': phones})


def parser_page(request):
    return render(request, 'parser_page.html')


# Запуск парсера
@csrf_exempt
def run_parser(request):
    if request.method == 'POST':
        try:
            # Путь к вашему парсеру
            parser_path = os.path.join(
                os.path.dirname(__file__),
                'parser',
                'pet_project_phone',
                'pet_project_phone.py'
            )

            # Запускаем парсер в отдельном потоке
            def run_parser_thread():
                try:
                    # Используем subprocess для запуска
                    result = subprocess.run(
                        [sys.executable, parser_path],
                        capture_output=True,
                        text=True,
                        timeout=300  # 5 минут максимум
                    )
                    print("Парсер завершен")
                    print(result.stdout)
                    if result.stderr:
                        print("Ошибки:", result.stderr)
                except Exception as e:
                    print(f"Ошибка запуска парсера: {e}")

            # Запускаем в отдельном потоке
            thread = threading.Thread(target=run_parser_thread)
            thread.daemon = True
            thread.start()

            return JsonResponse({
                'status': 'success',
                'message': 'Парсер запущен'
            })

        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': str(e)
            })

    return JsonResponse({'status': 'error', 'message': 'Метод не поддерживается'})


# Получение статуса (для EventSource)
def parser_status(request):
    def event_stream():
        # Отправляем начальное сообщение
        yield f"data: {json.dumps({'type': 'log', 'level': 'info', 'message': '🔄 Парсер запущен...'})}\n\n"

        # Имитация прогресса (замените на реальный)
        steps = [
            (10, '📂 Чтение данных...'),
            (25, '🔍 Парсинг страниц...'),
            (50, '📊 Обработка информации...'),
            (75, '💾 Сохранение в базу данных...'),
            (90, '🔄 Завершение...'),
            (100, '✅ Готово!')
        ]

        for percent, message in steps:
            time.sleep(0.5)  # Имитация работы
            yield f"data: {json.dumps({'type': 'progress', 'percent': percent, 'message': message})}\n\n"
            yield f"data: {json.dumps({'type': 'log', 'level': 'info', 'message': message})}\n\n"

        # Подсчитываем добавленные записи
        count = Phons.objects.count()

        yield f"data: {json.dumps({'type': 'complete', 'message': f'Добавлено {count} записей', 'count': count})}\n\n"

    response = StreamingHttpResponse(event_stream(), content_type='text/event-stream')
    response['Cache-Control'] = 'no-cache'
    response['X-Accel-Buffering'] = 'no'
    return response