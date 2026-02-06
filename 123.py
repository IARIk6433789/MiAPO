import time
import threading

interrupt_queue = []

def interrupt_handler(priority, name):
    print(f"Прерывание '{name}' с приоритетом {priority} обработано")
    time.sleep(1)

def generate_interrupt(priority, name):
    interrupt_queue.append((priority, name))
    interrupt_queue.sort(reverse=True)

def main_loop():
    while interrupt_queue:
        priority, name = interrupt_queue.pop(0)
        interrupt_handler(priority, name)

generate_interrupt(1, "Сетевое")
generate_interrupt(3, "Клавиатура")
generate_interrupt(2, "Дисковое")
main_loop()

    

    
