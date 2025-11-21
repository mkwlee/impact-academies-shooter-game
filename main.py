from utils import prompt_section, pause, clear_screen
from character import Character, weapons
from enemy import Enemy
from player import Player
from battle import Battle

accuracy_stat = 0
health_stat = 10
speed_stat = 0
luck_stat = 0

if __name__ == "__main__":
    prompt_section("WELCOME TO THE GAME")
    print("In this game, you will embark on an exciting adventure!")
    pause()

    player = Player()

    prompt_section("STARTING EQUIPMENT")
    print("You automatically start with a basic Six-Shooter Pistol.")
    pause()

    
    battle_instance = Battle(player, Enemy("Bandit"))
    print("Next enemy approaches!")
    pause()
    battle_instace = Battle(player, Enemy("Outlaw"))
    print("Next enemy approaches!")
    pause()

    battle_instance = Battle(player, Enemy("Gunslinger"))
    prompt_section("CONGRATULATIONS!")
    print("Next enemy approaches!")
    pause()
    
    print("You have defeated all enemies and completed the game!")
    pause()
    print("Thank you for playing!")
    
