from utils import prompt_section, pause, clear_screen
from character import Character, weapons

enemies = {
    "Bandit": {
        "health": 5,
        "accuracy": 2,
        "speed": 1,
        "luck": 0,
        "weapon": "Rifle",
        "description": "A sneaky bandit looking to cause trouble.",
        "death_message": "The bandit falls to the ground, defeated.",
        "win_message": "The bandit laughs victoriously as you fall.",
        "loot": ["Rifle", "Health Potion", "Upgrade"]
    },
    "Outlaw": {
        "health": 7,
        "accuracy": 3,
        "speed": 4,
        "luck": 0,
        "weapon": "Shotgun",
        "description": "A notorious outlaw known for quick draws.",
        "death_message": "The outlaw drops his shotgun and surrenders.",
        "win_message": "The outlaw stands over you, triumphant.",
        "loot": ["Shotgun", "Health Potion", "Upgrade"]
    },
    "Gunslinger": {
        "health": 10,
        "accuracy": 4,
        "speed": 6,
        "luck": 0,
        "weapon": "Six-Shooter Pistol",
        "description": "A legendary gunslinger with unmatched skills.",
        "death_message": "The gunslinger nods in respect as he falls.",
        "win_message": "The gunslinger tips his hat as you lie defeated.",
        "loot": ["Six-Shooter Pistol", "Health Potion", "Upgrade"]
    },
}

class Enemy(Character):

    def __init__(self, enemy_type):
        data = enemies[enemy_type]
        super().__init__(enemy_type, data["health"], data["accuracy"], data["speed"], data["luck"], data["weapon"])
        self.description = data["description"]
        self.death_message = data["death_message"]
        self.win_message = data["win_message"]
        self.loot = data["loot"]

    def describe(self):
        print(f"{self.name} - Health: {self.health}, Accuracy: {self.accuracy}, Speed: {self.speed}, Weapon: {self.current_weapon}")
        print(self.description)

    def choose_action(self):
        # Simple AI: 70% chance to attack, 30% chance to dodge
        from random import randint
        roll = randint(1, 100)
        if roll <= 70:
            return "attack"
        else:
            return "dodge"

    def display_death_message(self):
        prompt_section("ENEMY DEFEATED")
        print(self.death_message)
        pause()
    
    def display_win_message(self):
        prompt_section("ENEMY VICTORIOUS")
        print(self.win_message)
        pause()

    def get_loot(self, player):
        prompt_section("LOOT ACQUIRED")
        for item in self.loot:
            prompt_section(f"{item.upper()}")
            print(f"You have looted: {item}")
            if item == "Health Potion":
                player.heal(5)
                print("You used the Health Potion and restored 5 health!")
            elif item == "Upgrade":
                print("You can upgrade one of your stats by 1 point.")
                pause()

                prompt_section(f"{item.upper()}")
                print("Choose a stat to upgrade (1, 2, or 3): ")
                print("1. Accuracy")
                print("2. Speed")
                print("3. Luck")
                while True:
                    stat_choice = int(input("Enter the number of your choice: "))
                    if stat_choice in [1, 2, 3]:
                        break
                    else:
                        print("Invalid choice. Please choose accuracy, speed, or luck.")
                print(f"You have upgraded your {player.upgrade(stat_choice, 1)} by 1 point!")
            else:
                player.current_weapon = item
                print(f"You equipped the {item}!")
            pause()