import time
import sys

# ---------- Цвета (ANSI-коды, PyCharm их показывает) ----------
YELLOW = "\033[33m"
GREEN = "\033[32m"
CYAN = "\033[36m"
BLUE = "\033[34m"
BOLD = "\033[1m"
RESET = "\033[0m"


def slow_print(text, color=RESET, delay=0.07):
    """Печатает текст медленно, буква за буквой."""
    for ch in text:
        sys.stdout.write(color + ch)
        sys.stdout.flush()
        time.sleep(delay)
    print(RESET)


def draw_bear_and_car():
    """Рисует медведя рядом с машиной."""
    picture = r"""
        ___
       (o o)          ______
       ( V )         /|_||_\`.__
      /  |  \       (   _    _ _\
        | |         =`-(_)--(_)-'
       _| |_
    """
    for line in picture.split("\n"):
        sys.stdout.write(YELLOW + line + RESET + "\n")


def drive(n=24):
    """Машинка с медведем 'едет' по экрану — по диагонали вниз."""
    car = "( ^_^ )==[ БИ-БИ! ]==0"
    for i in range(n):
        sys.stdout.write(" " * i + GREEN + car + RESET + "\n")
        time.sleep(0.12)


print()
slow_print("Идёт медведь по лесу. Видит — машина стоит.", GREEN, 0.08)
time.sleep(0.8)

draw_bear_and_car()

slow_print("Медведь открыл дверь, сел и поехал.", CYAN, 0.08)
time.sleep(0.6)

drive()

time.sleep(0.5)
slow_print("Инспектор ГИБДД останавливает:", BLUE, 0.06)
slow_print("— Так, медведь! Предъявите права!", BLUE, 0.06)
time.sleep(0.8)
slow_print(BOLD + "— Зачем? Я и так уже поехал!" + RESET, YELLOW, 0.1)
time.sleep(0.8)
slow_print("Инспектор почесал голову и махнул рукой: главное — влево не поворачивай.", CYAN, 0.05)
print()

