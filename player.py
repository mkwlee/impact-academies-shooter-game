from utils import prompt_section, pause, clear_screen
from character import Character, weapons

class Player(Character):
    def __init__(self):
        prompt_section("CHARACTER CREATION")
        self.name = input("Enter your character's name: ")
        self.health = 10
        self.accuracy, self.speed, self.luck = self.set_stats()
        self.current_weapon = "Six-Shooter Pistol"
    
    def choose_stat(self, stat_name, options):
        while True:
            try:
                value = int(input(f"Choose {stat_name} {options}: "))
                if value in options:
                    
                    return value
                else:
                    print(f"Invalid choice. Please choose from {options}.")
            except ValueError:
                print("Please enter a valid number.")
    
    def set_stats(self):
        stat_options = [2, 3, 5]

        prompt_section("SET YOUR STATS")
        print("Distribute your stats.") 
        print("Health is automatically 10.")
        print("You have three options for Accuracy, Speed, and Luck that you can distribute: 2, 3, or 5.")
        pause()
        
        prompt_section("SET YOUR ACCURACY")
        accuracy_stat = self.choose_stat("Accuracy", stat_options)
        stat_options.remove(accuracy_stat)

        prompt_section("SET YOUR SPEED")
        speed_stat = self.choose_stat("Speed", stat_options)
        stat_options.remove(speed_stat)

        prompt_section("SET YOUR LUCK")
        luck_stat = self.choose_stat("Luck", stat_options)
        stat_options
        print(f"Stats set! Accuracy: {accuracy_stat}, Speed: {speed_stat}, Luck: {luck_stat}")
        return accuracy_stat, speed_stat, luck_stat
    
    def upgrade(self, stat_name, increase_amount):
        if stat_name == "accuracy":
            self.accuracy += increase_amount
            return "Accuracy"
        elif stat_name == "speed":
            self.speed += increase_amount
            return "Speed"
        elif stat_name == "luck":
            self.luck += increase_amount
            return "Luck"