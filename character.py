from random import randint

weapons = {
    "Six-Shooter Pistol": {
        "damage": 2
    },
    "Rifle": {
        "damage": 3
    },
    "Shotgun": {
        "damage": 4
    },
}

class Character():
    def __init__(self, name, health, accuracy, speed, luck, weapon):
        self.name = name
        self.health = health
        self.accuracy = accuracy
        self.speed = speed
        self.luck = luck
        self.current_weapon = weapon
    
    def is_dead(self):
        return self.health <= 0
    
    def take_damage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0
    
    def heal(self, amount):
        self.health += amount
        if self.health > 10:
            self.health = 10
    
    def attack(self, target):
        hit_bonus = self.accuracy * 5
        hit_bonus += self.luck * 2
        roll = randint(1, 100)
        if roll + hit_bonus >= target:
            return True
        else:
            return False
    
    def dodge(self):
        dodge_bonus = self.speed * 5
        roll = randint(1, 100) + dodge_bonus
        return dodge_bonus
    
    def get_damage(self):
        return weapons[self.current_weapon]["damage"]