import json
import os
from telethon import TelegramClient
import pendulum
import asyncio


def load_config():
    """Загрузка конфигурации из config.json"""
    config_file = 'config.json'
    if not os.path.exists(config_file):
        print(f"Ошибка: файл {config_file} не найден. Создай его по шаблону.")
        print(
            'Пример config.json:\n{\n  "api_id": 1234567,\n  "api_hash": "your_api_hash_here",\n  "phone": "+1234567890",\n  "chat_id": -1001234567890\n}')
        exit(1)
    try:
        with open(config_file, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Ошибка при чтении {config_file}: {e}")
        exit(1)


# Загрузи конфигурацию
config = load_config()
API_ID = config['api_id']
API_HASH = config['api_hash']
PHONE = config['phone']
CHAT_ID = config['chat_id']

# Создай клиент
client = TelegramClient('session_name', API_ID, API_HASH)


async def send_single_message(entity, message_text, index, total):
    """Отправка одного сообщения с выводом статуса"""
    try:
        await client.send_message(entity, message_text)
        print(f"Сообщение {index + 1}/{total} отправлено!")
    except Exception as e:
        print(f"Ошибка при отправке сообщения {index + 1}: {e}")


async def main():
    # Подключись и авторизуйся
    await client.start(phone=PHONE)

    # Если это первый запуск, введи код из Telegram
    if not await client.is_user_authorized():
        await client.send_code_request(PHONE)
        code = input('Введите код из Telegram: ')
        await client.sign_in(PHONE, code)

    # Запрос данных у пользователя
    message_text = input("Введите текст сообщения: ")

    # Пошаговый ввод времени
    try:
        year = int(input("Введите год (например, 2025): "))
        month = int(input("Введите месяц (1-12): "))
        day = int(input("Введите день (1-31): "))
        hour = int(input("Введите час (0-23): "))
        minute = int(input("Введите минуту (0-59): "))
    except ValueError:
        print("Ошибка: все значения времени должны быть числами.")
        return

    # Количество сообщений
    try:
        num_messages = int(input("Введите количество сообщений (1-20): "))
        if num_messages < 1 or num_messages > 20:
            print("Ошибка: количество сообщений должно быть от 1 до 20 (из-за лимитов Telegram).")
            return
    except ValueError:
        print("Ошибка: введите число для количества сообщений.")
        return

    # Парсинг времени (по Минску)
    try:
        send_time = pendulum.datetime(year, month, day, hour, minute, tz='Europe/Minsk')
    except Exception as e:
        print(f"Ошибка: неверные значения времени. Убедись, что дата и время корректны. Ошибка: {e}")
        return

    # Текущее время в Минске
    now = pendulum.now('Europe/Minsk')
    time_diff = send_time - now

    # Проверка, что время в будущем
    if time_diff.total_seconds() <= 0:
        print("Ошибка: указанное время уже прошло или совпадает с текущим.")
        return

    # Показать, через сколько отправится
    print(
        f"Сообщение будет отправлено через {time_diff.in_words(locale='ru')} (в {send_time.strftime('%Y-%m-%d %H:%M')} по Минску).")

    # Подожди до указанного времени
    await asyncio.sleep(time_diff.total_seconds())

    # Получи доступ к группе
    try:
        entity = await client.get_entity(CHAT_ID)
    except Exception as e:
        print(f"Ошибка: не удалось получить группу. Проверь chat_id. Ошибка: {e}")
        return

    # Последовательная отправка (быстрая, ~0.1–0.5 сек на сообщение)
    for i in range(num_messages):
        await send_single_message(entity, message_text, i, num_messages)

    print("Все сообщения отправлены!")


# Запусти клиент
with client:
    client.loop.run_until_complete(main())