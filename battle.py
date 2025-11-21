from utils import prompt_section, pause, clear_screen 

class Battle():

    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy
        self.start_battle()

    def start_battle(self):
        prompt_section("BATTLE START!")
        self.enemy.describe()
        pause()
        self.battle_loop()
        

    def player_turn(self):
        prompt_section("CHOOSE YOUR ACTION")
        print(f"{self.player.name} Health: {self.player.health} | {self.enemy.name} Health: {self.enemy.health}")
        

        while True:
            print("Choose your action (1 or 2):")
            print("1. Attack")
            print("2. Dodge")
            choice = input("Enter the number of your choice: ")
            if choice in ["1", "2"]:
                break

        if choice == "1":
            prompt_section("CHOOSE YOUR ACTION")
            print(f"You chose to attack with your {self.player.current_weapon}!")
            pause()
            return "attack"
        elif choice == "2":
            prompt_section("CHOOSE YOUR ACTION")
            print("You chose to dodge!")
            pause
            return "dodge"
    
    def battle_loop(self):
        player_action, enemy_action = "", ""
        round_counter = 1
        while self.player.health > 0 and self.enemy.health > 0:
            prompt_section(f"ROUND {round_counter}")
            print(f"{self.player.name} Health: {self.player.health} | {self.enemy.name} Health: {self.enemy.health}")
            round_counter += 1

            player_action = self.player_turn()
            enemy_action = self.enemy.choose_action()

            if player_action == "dodge": ## Player goes first
                if enemy_action == "attack":
                    prompt_section("ENEMY ACTION")
                    print(f"{self.enemy.name} is attacking!")
                    pause()

                    if self.enemy.attack(self.player.dodge()):
                        self.player.take_damage(self.enemy.get_damage())

                        prompt_section("ROUND RESULT")
                        print(f"{self.enemy.name} hit you for {self.enemy.get_damage()} damage!")
                        pause()
                    else:
                        prompt_section("ROUND RESULT")
                        print(f"You dodged {self.enemy.name}'s attack!")
                        pause()

                elif enemy_action == "dodge":
                    prompt_section("ENEMY ACTION")
                    print(f"{self.enemy.name} is dodging!")
                    pause()

                    prompt_section("ROUND RESULT")
                    print(f"Both {self.player.name} and {self.enemy.name} dodged!")
                    pause()
                continue


            if enemy_action == "dodge": ## Enemy goes first
                prompt_section("ENEMY ACTION")
                print(f"{self.enemy.name} is dodging!")
                pause()

                if self.player.attack(self.enemy.dodge()):
                    self.enemy.take_damage(self.player.get_damage())
                    prompt_section("ROUND RESULT")
                    print(f"You hit {self.enemy.name} for {self.player.get_damage()} damage!")
                    pause()
                else:
                    prompt_section("ROUND RESULT")
                    print(f"{self.enemy.name} dodged your attack!")
                    pause()
            else:
                prompt_section("ENEMY ACTION")
                print(f"{self.enemy.name} is attacking!")
                pause()

                if self.player.attack(self.enemy.speed*5):
                    self.enemy.take_damage(self.player.get_damage())
                    prompt_section("ROUND RESULT")
                    print(f"You hit {self.enemy.name} for {self.player.get_damage()} damage!")
                    pause()
                else:
                    prompt_section("ROUND RESULT")
                    print(f"{self.enemy.name} dodged your attack!")
                    pause()

                if self.enemy.health <= 0:
                    continue

                if self.enemy.attack(self.player.dodge()):
                    self.player.take_damage(self.enemy.get_damage())
                    prompt_section("ROUND RESULT")
                    print(f"{self.enemy.name} hit you for {self.enemy.get_damage()} damage!")
                    pause()
                else:
                    prompt_section("ROUND RESULT")
                    print(f"You dodged {self.enemy.name}'s attack!")
                    pause()

        if self.player.health > 0:
            prompt_section("YOU WON")
            self.enemy.display_death_message()
            self.enemy.get_loot(self.player)
        else:
            prompt_section("YOU LOST")
            self.enemy.display_win_message()