# Реалізація черги для обробки заявок

from queue import Queue
import time

queue = Queue()

order = 0

def generate_request():
    global order
    order += 1
    new_request = f"Заявка {order}"

    queue.put(new_request)
    print(f"Створено: {new_request}")

def process_request():
    if not queue.empty():
        task = queue.get()
        print(f"Обробка заявки: {task}")
    else:
        print("Черга порожня. Немає заявок для обробки.")

def main():
        while True:
            command = input("\nНатисніть Enter, щоб створити й обробити заявку, або q для виходу: ")

            if command.lower() == 'q':
                print("Вихід з програми.")
                break

            generate_request()
            process_request()
            time.sleep(1)

if __name__ == "__main__":
    main()