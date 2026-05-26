import random
import json



class Player:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.inventory = ["potion","sword", "shield", "gold"]
        self.powers = ["slash", "block", "dodge"]
        
    def attack(self):
        damage = random.randint(10, 20)
        return damage
    def heal(self):
        heal_amount = random.randint(5, 10)
        self.hp += heal_amount
        self.hp = min(100, self.hp)
        return heal_amount
    def take_damage(self, damage):
        self.hp -= damage
        self.hp = max(0, self.hp)
        return self.hp
    

class Dragon:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.powers = ["fire breath", "tail swipe", "claw attack"]

    def attack(self):
        damage = random.randint(8, 15)
        return damage
    def heal(self):
        heal_amount = random.randint(10, 20)
        self.hp += heal_amount
        self.hp = min(100, self.hp)
        return heal_amount
    def take_damage(self, damage):
        self.hp -= damage
        self.hp = max(0, self.hp)
        return self.hp
    

class BattleSystem:
    def player_attack(self, player, dragon):
        damage = player.attack()
        dragon.take_damage(damage)
        return damage

    def dragon_attack(self, dragon, player):
        damage = dragon.attack()
        player.take_damage(damage)
        return damage


class SaveSystem:
    def save_game(self):
            data = {
                "player_name": self.player.name,
                "player_hp": self.player.hp,
                "player_inventory": self.player.inventory,
                "dragon_name": self.dragon.name,
                "dragon_hp": self.dragon.hp,
                "loot": self.loot
            }
            with open("battle_state.json", "w") as file:
                json.dump(data, file, indent=4)

    def load_game(self):
            try:
                with open("battle_state.json", "r") as file:
                    data = json.load(file)
                    self.player.name = data["player_name"]
                    self.player.hp = data["player_hp"]
                    self.player.inventory = data["player_inventory"]
                    self.dragon.name = data["dragon_name"]
                    self.dragon.hp = data["dragon_hp"]
                    self.loot = data["loot"]
            except FileNotFoundError:
                print("No saved game found.")
    
class Battle:
    def __init__(self, player, dragon):
        self.player = player
        self.dragon = dragon
        self.loot = None
    battle = BattleSystem()

    def start_battle(self):
            try:
                while self.player.hp > 0 and self.dragon.hp > 0:
                        choices = int(input("1: attack, 2: heal, 3: run, 4: use potion: "))
                        if choices == 1:
                            player_damage = self.player.attack()
                            self.dragon.hp -= player_damage
                            self.dragon.hp = max(0, self.dragon.hp)
                            print(f"{self.player.name} attacks {self.dragon.name} for {player_damage} damage. {self.dragon.name} HP: {self.dragon.hp}")
                            with open("battle_log.txt", "a") as log_file:
                                log_file.write(f"{self.player.name} attacks {self.dragon.name} for {player_damage} damage. {self.dragon.name} HP: {self.dragon.hp}\n")
                        elif choices == 2:
                            if self.player.inventory:
                                heal_amount = random.randint(5, 10)
                                self.player.hp += heal_amount
                                self.player.hp = min(100, self.player.hp)
                                self.player.inventory.remove("potion")  # Remove the potion after using it
                                with open("battle_log.txt", "a") as log_file:
                                    log_file.write(f"{self.player.name} uses a potion and heals for {heal_amount} HP. {self.player.name} HP: {self.player.hp}\n")
                                    print(f"{self.player.name} used a potion and healed for {heal_amount} HP")
                            else:
                                print("You have no potions left!")
                        elif choices == 3:
                            escape = random.choice([True, False])
                            if escape:

                                with open("battle_log.txt", "a") as log_file:
                                        log_file.write(f"{self.player.name} fled from the battle.\n")
                                print("You fled from the battle!")
                                return
                            else:
                                with open("battle_log.txt", "a") as log_file:
                                        log_file.write(f"{self.player.name} failed to flee from the battle.\n")
                                print("Failed to flee! The battle continues.")
                        elif choices == 4:
                            if self.player.inventory:
                                heal_amount = random.randint(20, 35)
                                self.player.hp += heal_amount
                                self.player.hp = min(100, self.player.hp)
                                self.player.inventory.remove("potion")  # Remove the potion after using it
                                with open("battle_log.txt", "a") as log_file:
                                    log_file.write(f"{self.player.name} uses a potion and heals for {heal_amount} HP. {self.player.name} HP: {self.player.hp}\n")
                                    print(f"{self.player.name} used a potion and healed for {heal_amount} HP")
                            else:
                                print("You have no potions left!")
                        else:
                            print("Invalid choice. Please choose 1, 2, 3, or 4.")
                            return
                        self.dragon.hp = max(0, self.dragon.hp)
                        
                        if self.dragon.hp <= 0:
                            self.loot = random.choice(["gold", "sword", "shield"])
                            self.player.inventory.append(self.loot)
                            with open("battle_log.txt", "a") as log_file:
                                log_file.write(f"{self.player.name} wins and loots {self.loot} from {self.dragon.name}.\n")
                            print(f"{self.player.name} wins! You loot {self.loot} from {self.dragon.name}.")
                            break

                        dragon_damage = self.dragon.attack()
                        dragon_miss = random.choice([True, False])
                        if dragon_miss:
                            print(f"{self.dragon.name} missed the attack!")
                            with open("battle_log.txt", "a") as log_file:
                                log_file.write(f"{self.dragon.name} missed the attack!\n")

                        else:
                            dragon_damage = self.dragon.attack()


                        self.player.hp -= dragon_damage
                        self.player.hp = max(0, self.player.hp)
                        print(f"{self.dragon.name} attacks {self.player.name} for {dragon_damage} damage. {self.player.name} HP: {self.player.hp}")
                        with open("battle_log.txt", "a") as log_file:
                            log_file.write(f"{self.dragon.name} attacks {self.player.name} for {dragon_damage} damage. {self.player.name} HP: {self.player.hp}\n")
                        if self.player.hp <= 0:
                            print(f"{self.dragon.name} wins!")
                            break
            except ValueError:
                print("Invalid input. Please enter a number corresponding to your choice.")
if __name__ == "__main__":
    player_name = input("Enter your player's name: ")
    player = Player(player_name)
    dragon = Dragon("Smaug")
    battle = Battle(player, dragon)
    battle.start_battle()
    data = {
        "player_name": player.name,
        "player_hp": player.hp,
        "player_inventory": player.inventory,
        "dragon_name": dragon.name,
        "dragon_hp": dragon.hp,
        "loot": battle.loot
    }

    json.dump(data, open("battle_state.json", "w"), indent=4)

    with open("battle_summary.json", "w") as file:
        json.dump(data, file, indent=4)

