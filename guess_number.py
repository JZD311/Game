#!/usr/bin/env python3
"""
Простая консольная игра "Угадай число"
Компьютер загадывает число, а вы должны его угадать!
"""

import random
import sys

def main():
    print("=" * 50)
    print("🎮 ИГРА: УГАДАЙ ЧИСЛО!")
    print("=" * 50)
    print()
    print("Правила:")
    print("- Я загадал число от 1 до 100")
    print("- У вас есть 7 попыток, чтобы угадать")
    print("- После каждой попытки я подскажу: больше или меньше")
    print()
    
    # Загадываем число
    secret_number = random.randint(1, 100)
    attempts = 7
    guessed = False
    
    for attempt in range(1, attempts + 1):
        print(f"\nПопытка {attempt} из {attempts}")
        
        while True:
            try:
                guess = input("Введите ваше число (1-100): ")
                
                # Проверка на выход
                if guess.lower() in ['q', 'quit', 'exit']:
                    print(f"\nВы вышли из игры. Загаданное число было: {secret_number}")
                    return
                
                guess_num = int(guess)
                
                if guess_num < 1 or guess_num > 100:
                    print("❌ Число должно быть от 1 до 100!")
                    continue
                    
                break
                
            except ValueError:
                print("❌ Пожалуйста, введите целое число!")
            except KeyboardInterrupt:
                print(f"\n\nИгра прервана. Загаданное число было: {secret_number}")
                return
        
        # Проверяем догадку
        if guess_num == secret_number:
            print("\n" + "🎉" * 20)
            print(f"ПОЗДРАВЛЯЮ! Вы угадали число {secret_number}!")
            print(f"Вам понадобилось попыток: {attempt}")
            
            if attempt <= 3:
                print("🏆 Отличный результат! Вы настоящий мастер!")
            elif attempt <= 5:
                print("👍 Хорошая работа!")
            else:
                print("😅 Повезло, но можно лучше!")
            print("🎉" * 20)
            guessed = True
            break
            
        elif guess_num < secret_number:
            print("📈 Моё число БОЛЬШЕ!")
        else:
            print("📉 Моё число МЕНЬШЕ!")
    
    if not guessed:
        print("\n" + "=" * 50)
        print("😔 К сожалению, попытки закончились!")
        print(f"Загаданное число было: {secret_number}")
        print("Не сдавайтесь, попробуйте ещё раз!")
        print("=" * 50)
    
    # Предложение сыграть ещё раз
    print()
    play_again = input("Хотите сыграть ещё раз? (да/нет): ").lower().strip()
    if play_again in ['да', 'д', 'yes', 'y']:
        print("\n" + "=" * 50)
        main()
    else:
        print("\nСпасибо за игру! До свидания! 👋")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nИгра завершена. До свидания! 👋")
        sys.exit(0)
