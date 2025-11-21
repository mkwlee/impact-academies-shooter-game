import os
def clear_screen():
    """Clear the console on Windows, macOS, or Linux."""
    os.system("cls")

def pause(message="Press Enter to continue..."):
    """Show a pause prompt for the user."""
    print()
    input(message)
    clear_screen()

def prompt_section(title):
    """Clear the screen and display a big section title."""
    clear_screen()
    print("=" * 50)
    print(f"{title}".center(50))
    print("=" * 50)
    print()