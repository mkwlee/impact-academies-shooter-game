import os
from utils import prompt_section, pause, clear_screen

def choose_stat(stat_name, options):
    while True:
        try:
            value = int(input(f"Choose {stat_name} {options}: "))
            if value in options:
                
                return value
            else:
                print(f"Invalid choice. Please choose from {options}.")
        except ValueError:
            print("Please enter a valid number.")


def set_stats():
    accuracy_stat, speed_stat, luck_stat
    stat_options = [3, 6, 9]

    prompt_section("SET YOUR STATS")
    print("Distribute your stats.") 
    print("Health is automatically 10.")
    print("You have three options for Accuracy, Speed, and Luck that you can distribute: 3, 6, or 9.")
    pause()
    
    prompt_section("SET YOUR ACCURACY")
    accuracy_stat = choose_stat("Accuracy", stat_options)
    stat_options.remove(accuracy_stat)

    prompt_section("SET YOUR SPEED")
    speed_stat = choose_stat("Speed", stat_options)
    stat_options.remove(speed_stat)

    prompt_section("SET YOUR LUCK")
    luck_stat = choose_stat("Luck", stat_options)
    stat_options
    print(f"Stats set! Accuracy: {accuracy_stat}, Speed: {speed_stat}, Luck: {luck_stat}")
    return accuracy_stat, speed_stat, luck_stat