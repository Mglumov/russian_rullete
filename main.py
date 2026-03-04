import random
import os
import time

os.system("cls")
p1 = input("Игрок 1: ")
p2 = input("Игрок 2: ")

if p1 == "" or p2 == "":
    print("Пожалуйста напишите имена игроков")
    quit()

patroni = int(input("Патронов (1-6) "))

def anim(cooldown, player):
    print(f"{player} подносит револьер к виску...")
    time.sleep(cooldown)
    print(f"{player} тежяло дыша нажимает на курок...")
    
def anim_alive(cooldown, player):
    print(f"❇ Щелчок! Выстрела не было....")

def anim_dead(cooldown, player):
    print(f"💥 БАХ, {player} умер....")

def dead(player):
    anim(0.5, player)
    anim_dead(0.5, player)

def alive(player):
    anim(0.5, player)
    anim_alive(0.5, player)

print("\nНачинаем!")
active_player = 1

for patron in range(patroni):
    if active_player == 1:
        print(f"Ход 1 игрока {p1}")
        input("Нажмите Enter для продолжения...")

        life = random.randint(0, 1)

        if life == 0:
            dead(p1)
        else:
            alive(p1)
        
        active_player = 0
    else:
        print(f"Ход 2 игрока {p2}")
        input("Нажмите Enter для продолжения...")

        life = random.randint(0, 1)

        if life == 0:
            dead(p2)
        else:
            alive(p2)

        active_player = 1
