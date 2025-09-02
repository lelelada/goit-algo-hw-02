import queue
import time
import random

# Створення черги заявок
requests_queue = queue.Queue()
request_id_counter = 0

def generate_request():
    """
    Генерує нову заявку з унікальним ідентифікатором
    та додає її до черги.
    """
    global request_id_counter
    request_id_counter += 1
    request = f"Заявка №{request_id_counter}"
    requests_queue.put(request)
    print(f"[{time.strftime('%H:%M:%S')}] Створено та додано до черги: {request}")

def process_request():
    """
    Видаляє заявку з черги та імітує її обробку.
    """
    if not requests_queue.empty():
        request = requests_queue.get()
        print(f"[{time.strftime('%H:%M:%S')}] Обробляється: {request}")
        # Імітація часу обробки
        time.sleep(random.uniform(0.1, 0.5))
        print(f"[{time.strftime('%H:%M:%S')}] Обробка завершена: {request}")
    else:
        print(f"[{time.strftime('%H:%M:%S')}] Черга заявок пуста.")

def main_loop(simulation_time_seconds):
    """
    Головний цикл, що імітує роботу сервісного центру.
    """
    end_time = time.time() + simulation_time_seconds
    
    print("Симуляція розпочата. Натисніть Ctrl+C для виходу.")
    
    try:
        while time.time() < end_time:
            # Імітуємо випадковий час між генерацією заявок
            if random.random() < 0.7:  # Ймовірність генерації нової заявки
                generate_request()
            
            # Імітуємо обробку заявок
            process_request()
            
            # Невелика пауза для імітації часу
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        print("\nСимуляція перервана користувачем.")
    finally:
        print(f"\nЗагальна кількість оброблених заявок: {requests_queue.qsize()}")
        print("Симуляція завершена.")

# Запуск програми на 30 секунд
if __name__ == "__main__":
    main_loop(30)