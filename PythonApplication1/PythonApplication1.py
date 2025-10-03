import turtle
import math
import random
from datetime import datetime

# Настройка экрана
screen = turtle.Screen()
screen.bgcolor("lightyellow")
screen.title("С Днем Учителя!")
screen.setup(1000, 700)
screen.colormode(255)

def draw_flower(x, y, color, size=1.0):
    """Рисует цветок для букета"""
    flower = turtle.Turtle()
    flower.speed(0)
    flower.hideturtle()
    flower.penup()
    flower.goto(x, y)
    
    # Стебель
    flower.pendown()
    flower.color("green")
    flower.pensize(4 * size)
    flower.setheading(90)
    flower.forward(60 * size)
    
    # Лепестки
    flower.pensize(2 * size)
    for i in range(6):
        flower.penup()
        flower.forward(15 * size)
        flower.pendown()
        flower.color(color)
        flower.begin_fill()
        flower.circle(20 * size, 60)
        flower.left(120)
        flower.circle(20 * size, 60)
        flower.end_fill()
        flower.penup()
        flower.backward(15 * size)
        flower.pendown()
        flower.right(60)
    
    # Сердцевина
    flower.penup()
    flower.forward(15 * size)
    flower.pendown()
    flower.color("yellow")
    flower.begin_fill()
    flower.circle(8 * size)
    flower.end_fill()

def draw_book(x, y):
    """Рисует книгу"""
    book = turtle.Turtle()
    book.speed(0)
    book.hideturtle()
    book.penup()
    book.goto(x, y)
    book.pendown()
    
    book.color("navy")
    book.begin_fill()
    for _ in range(2):
        book.forward(60)
        book.left(90)
        book.forward(40)
        book.left(90)
    book.end_fill()
    
    # Корешок книги
    book.color("darkred")
    book.begin_fill()
    book.forward(60)
    book.left(90)
    book.forward(40)
    book.left(90)
    book.forward(10)
    book.left(90)
    book.forward(40)
    book.left(90)
    book.forward(10)
    book.end_fill()
    
    # Надпись на книге
    book.penup()
    book.goto(x + 15, y + 15)
    book.color("gold")
    book.write("Знания", font=("Arial", 10, "bold"))

def draw_apple(x, y):
    """Рисует яблоко"""
    apple = turtle.Turtle()
    apple.speed(0)
    apple.hideturtle()
    apple.penup()
    apple.goto(x, y)
    apple.pendown()
    
    # Яблоко
    apple.color("red")
    apple.begin_fill()
    apple.circle(15)
    apple.end_fill()
    
    # Черенок
    apple.penup()
    apple.goto(x, y + 15)
    apple.pendown()
    apple.color("brown")
    apple.pensize(3)
    apple.setheading(90)
    apple.forward(10)
    
    # Листик
    apple.penup()
    apple.goto(x + 5, y + 20)
    apple.pendown()
    apple.color("green")
    apple.begin_fill()
    apple.circle(8, 180)
    apple.end_fill()

def draw_globe(x, y):
    """Рисует глобус"""
    globe = turtle.Turtle()
    globe.speed(0)
    globe.hideturtle()
    globe.penup()
    globe.goto(x, y)
    globe.pendown()
    
    # Основа глобуса
    globe.color("lightblue")
    globe.begin_fill()
    globe.circle(25)
    globe.end_fill()
    
    # Подставка
    globe.penup()
    globe.goto(x - 15, y - 25)
    globe.pendown()
    globe.color("brown")
    globe.begin_fill()
    globe.forward(30)
    globe.right(90)
    globe.forward(10)
    globe.right(90)
    globe.forward(30)
    globe.right(90)
    globe.forward(10)
    globe.end_fill()

def draw_pencil(x, y):
    """Рисует карандаш"""
    pencil = turtle.Turtle()
    pencil.speed(0)
    pencil.hideturtle()
    pencil.penup()
    pencil.goto(x, y)
    pencil.pendown()
    
    # Основа карандаша
    colors = ["red", "yellow", "blue", "green"]
    pencil.color(colors[0])
    pencil.begin_fill()
    pencil.setheading(90)
    for i in range(4):
        pencil.color(colors[i])
        pencil.forward(40)
        pencil.right(90)
    pencil.end_fill()
    
    # Грифель
    pencil.penup()
    pencil.goto(x, y + 40)
    pencil.pendown()
    pencil.color("gray")
    pencil.begin_fill()
    pencil.setheading(45)
    pencil.forward(10)
    pencil.right(90)
    pencil.forward(10)
    pencil.right(90)
    pencil.forward(10)
    pencil.end_fill()

def draw_chalkboard():
    """Рисует классную доску"""
    board = turtle.Turtle()
    board.speed(0)
    board.hideturtle()
    board.penup()
    board.goto(-200, 100)
    board.pendown()
    
    # Доска
    board.color("darkgreen")
    board.begin_fill()
    for _ in range(2):
        board.forward(400)
        board.right(90)
        board.forward(200)
        board.right(90)
    board.end_fill()
    
    # Рамка доски
    board.penup()
    board.goto(-210, 110)
    board.pendown()
    board.color("brown")
    board.pensize(5)
    for _ in range(2):
        board.forward(420)
        board.right(90)
        board.forward(220)
        board.right(90)
    
    # Надпись на доске
    board.penup()
    board.goto(-180, 50)
    board.color("white")
    board.write("С Днем Учителя!", font=("Arial", 24, "bold"))
    
    board.penup()
    board.goto(-150, 0)
    board.write("Спасибо за ваше терпение", font=("Arial", 16, "normal"))
    
    board.penup()
    board.goto(-120, -30)
    board.write("и мудрость!", font=("Arial", 16, "normal"))

def draw_heart(x, y, size=1.0):
    """Рисует сердечко"""
    heart = turtle.Turtle()
    heart.speed(0)
    heart.hideturtle()
    heart.penup()
    heart.goto(x, y)
    heart.pendown()
    
    heart.color("red")
    heart.begin_fill()
    heart.setheading(0)
    
    # Рисуем сердечко
    for _ in range(2):
        heart.circle(10 * size, 180)
        heart.left(90)
        heart.circle(10 * size, 180)
        heart.left(90)
    
    heart.end_fill()

def draw_bouquet():
    """Рисует букет цветов для учителя"""
    colors = ["red", "pink", "purple", "magenta", "orange"]
    positions = [(-300, -150), (-250, -140), (-200, -150), (-150, -140), (-100, -150)]
    
    for i, (x, y) in enumerate(positions):
        draw_flower(x, y, colors[i], 1.2)
        
        # Добавляем сердечки рядом с цветами
        if i % 2 == 0:
            draw_heart(x + 30, y + 40, 0.8)

def draw_sun():
    """Рисует солнышко"""
    sun = turtle.Turtle()
    sun.speed(0)
    sun.hideturtle()
    sun.penup()
    sun.goto(300, 200)
    sun.pendown()
    
    sun.color("yellow")
    sun.begin_fill()
    sun.circle(30)
    sun.end_fill()
    
    # Лучи солнца
    sun.penup()
    sun.goto(300, 230)
    for _ in range(12):
        sun.pendown()
        sun.forward(20)
        sun.backward(20)
        sun.penup()
        sun.right(30)

def draw_decoration():
    """Рисует декоративные элементы"""
    # Воздушные шарики
    balloon_colors = ["red", "blue", "green", "yellow", "purple"]
    for i in range(5):
        x = -400 + i * 80
        y = 250
        
        ball = turtle.Turtle()
        ball.speed(0)
        ball.hideturtle()
        ball.penup()
        ball.goto(x, y)
        ball.pendown()
        
        ball.color(balloon_colors[i])
        ball.begin_fill()
        ball.circle(20)
        ball.end_fill()
        
        # Ниточка от шарика
        ball.penup()
        ball.goto(x, y - 20)
        ball.pendown()
        ball.color("black")
        ball.pensize(2)
        ball.setheading(270)
        ball.forward(30)

def draw_main_text():
    """Рисует главные поздравления"""
    text = turtle.Turtle()
    text.speed(0)
    text.hideturtle()
    text.penup()
    
    # Главная надпись
    text.goto(0, -250)
    text.color("darkblue")
    text.write("ДОРОГОЙ ДИНЕ СЕРГЕЕВНЕ", 
               font=("Arial", 28, "bold"), align="center")
    
    # Поздравление
    text.goto(0, -290)
    text.color("purple")
    text.write("Пусть ваша работа приносит радость и вдохновение!", 
               font=("Arial", 16, "normal"), align="center")
    
    # Дата
    text.goto(0, -320)
    text.color("darkred")
    current_year = datetime.now().year
    text.write(f"{current_year} учебный год", 
               font=("Arial", 14, "italic"), align="center")

def draw_teacher_day_card():
    """Основная функция рисования открытки"""
    # Очищаем экран
    turtle.clearscreen()
    screen.bgcolor("lightyellow")
    
    print("Рисую открытку...")
    
    # Рисуем элементы открытки
    draw_chalkboard()      # Классная доска
    draw_bouquet()         # Букет цветов
    draw_sun()             # Солнышко
    draw_decoration()      # Украшения
    
    # Школьные атрибуты
    draw_book(200, -100)    # Книга
    draw_apple(250, -100)   # Яблоко
    draw_globe(150, -100)   # Глобус
    draw_pencil(280, -100)  # Карандаш
    
    # Поздравления
    draw_main_text()
    
    print("Открытка готова!")
    print("\nС Днем Учителя! 🍎📚")

def animate_creation():
    """Анимация создания открытки"""
    messages = [
        "Готовлю открытку...",
        "Рисую классную доску...",
        "Собираю букет...",
        "Добавляю школьные атрибуты...",
        "Пишу поздравления...",
        "Открытка готова! 🎉"
    ]
    
    for i, message in enumerate(messages):
        print(f"\r{message}", end="", flush=True)
        turtle.ontimer(lambda: None, 1000)  # Пауза 1 секунда
    
    print()

def main():
    """Главная функция"""
    while True:
        print("\n" + "=" * 50)
        print("       ОТКРЫТКА КО ДНЮ УЧИТЕЛЯ")
        print("=" * 50)
        print("1. Создать открытку")
        print("2. Создать открытку с анимацией")
        print("3. Выход")
        
        choice = input("Выберите вариант (1-3): ").strip()
        
        if choice == '1':
            draw_teacher_day_card()
        elif choice == '2':
            animate_creation()
            draw_teacher_day_card()
        elif choice == '3':
            print("\nСпасибо! С Днем Учителя! 👩‍🏫👨‍🏫")
            break
        else:
            print("Неверный выбор! Попробуйте снова.")
        
        input("\nНажмите Enter чтобы продолжить...")

# Запуск программы
if __name__ == "__main__":
    try:
        main()
    except turtle.Terminator:
        print("\nПрограмма завершена.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")
    finally:
        turtle.bye()