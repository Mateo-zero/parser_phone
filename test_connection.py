# test_connection.py (в корне проекта)
import sys
from pathlib import Path

# Добавляем путь к проекту в sys.path
project_root = Path(__file__).resolve().parent
sys.path.insert(0, str(project_root))

# Импортируем настройки из вашего парсера
try:
    from pet_project_phone.config import headers, cookies
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    print("Проверьте, что файл config.py существует по пути:")
    print(f"   {project_root / 'Main' / 'parser' / 'pet_project_phone' / 'config.py'}")
    sys.exit(1)

import requests
import json


def test_connection():
    """Тестирование соединения с Mvideo"""

    print("🔍 Проверка соединения с Mvideo...")

    url = 'https://www.mvideo.ru/bff/products/v2/search'
    params = {
        'categoryIds': '205',
        'offset': '0',
        'limit': '1',
        'filterParams': 'WyJ0b2xrby12LW5hbGljaGlpIiwiLTEyIiwiZGEiXQ==',
    }

    try:
        response = requests.get(
            url,
            params=params,
            headers=headers,
            cookies=cookies,
            timeout=10
        )

        print(f"📊 Статус ответа: {response.status_code}")
        print(f"📋 Content-Type: {response.headers.get('Content-Type')}")

        if response.status_code == 200:
            try:
                data = response.json()
                total = data.get("body", {}).get("total", 0)
                print(f"✅ Соединение успешно!")
                print(f"📱 Всего товаров: {total}")

                # Показываем первый товар для проверки
                products = data.get("body", {}).get("products", [])
                if products:
                    print(f"\n📱 Первый товар:")
                    print(f"   ID: {products[0]}")

                return True

            except json.JSONDecodeError as e:
                print(f"❌ Ошибка парсинга JSON: {e}")
                print(f"📄 Текст ответа (первые 200 символов):")
                print(response.text[:200])
                return False

        else:
            print(f"❌ Ошибка HTTP: {response.status_code}")
            print(f"📄 Текст ответа:")
            print(response.text[:200])
            return False

    except requests.exceptions.Timeout:
        print("❌ Таймаут подключения. Проверьте интернет-соединение.")
        return False
    except requests.exceptions.ConnectionError:
        print("❌ Ошибка подключения. Проверьте доступ к сайту mvideo.ru")
        return False
    except Exception as e:
        print(f"❌ Неизвестная ошибка: {e}")
        return False


def check_config():
    """Проверка наличия файла config.py и его содержимого"""

    config_path = Path(__file__).resolve().parent / 'Main' / 'parser' / 'pet_project_phone' / 'config.py'

    print(f"\n🔍 Проверка файла config.py:")
    print(f"   Путь: {config_path}")
    print(f"   Существует: {config_path.exists()}")

    if config_path.exists():
        print(f"   ✅ Файл найден")

        # Проверяем содержимое
        try:
            with open(config_path, 'r') as f:
                content = f.read()
                if 'headers' in content:
                    print("   ✅ Заголовки (headers) присутствуют")
                if 'cookies' in content:
                    print("   ✅ Куки (cookies) присутствуют")

                # Проверяем, есть ли конкретные куки
                if 'mc_session_id' in content:
                    print("   ✅ mc_session_id настроена")
                else:
                    print("   ⚠️ mc_session_id не найдена (может потребоваться)")

        except Exception as e:
            print(f"   ❌ Ошибка чтения файла: {e}")
    else:
        print(f"   ❌ Файл не найден!")
        print(f"   Создайте файл по пути: {config_path}")


def main():
    """Главная функция"""

    print("=" * 50)
    print("🚀 ТЕСТ ПОДКЛЮЧЕНИЯ К MVIDEO")
    print("=" * 50)

    # Проверка config.py
    check_config()

    print("\n" + "=" * 50)

    # Тест соединения
    success = test_connection()

    print("\n" + "=" * 50)
    if success:
        print("✅ Все работает! Можно запускать парсер.")
        print("📝 Команда для запуска:")
        print("   python -m Main.parser.pet_project_phone.pet_project_phone")
    else:
        print("❌ Тест не пройден. Проверьте:")
        print("   1. Интернет-соединение")
        print("   2. Наличие cookies в config.py")
        print("   3. Доступность сайта mvideo.ru")
    print("=" * 50)


if __name__ == '__main__':
    main()