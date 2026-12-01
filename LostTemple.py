import random
import time
score = 0
inventory = []
rooms = {
    "entrance": {
        "name" : "--Entrance--",
        "description": "You are at the temple entrance.",
        "exits": {"north": "hall", "west": "garden"},
        "item": []
    },
    "hall": {
        "name" : "--Hall--",
        "description": "Torches flicker along a long hall.",
        "exits": {"south": "entrance", "east": "vault", "west": "west wing", "north": "north wing"},
        "item": ["candle"]
    },
    "vault": {
        "name" : "--Vault--",
        "description": "A sealed chest stands in the vault.",
        "exits": {"west": "hall", "north west": "north wing"},
        "item": ["treasure"]
    },
    "west wing": {
        "name" : "--West Wing--",
        "description": "The eerie west wing is silent.",
        "exits": {"east": "hall", "north": "tower", "south": "garden", "north east": "north wing"},
        "item": []
    },
    "north wing": {
        "name" : "--North Wing--",
        "description": "The untouched flower gathers dust.",
        "exits": {"south": "hall", "south east": "vault", "west": "west wing"},
        "item": ["flower"]
    },
    "tower": {
        "name" : "--Tower--",
        "description" : "Sunlight warms the tower stones.",
        "exits": {"south": "west wing", "south west": "gardens", "east": "study"},
        "item": ["skull"]
    },
    "garden": {
        "name" : "--Garden--",
        "description" : "Nature has taken over.",
        "exits":{"east": "entrance" , "north east": "tower", "underground": "underground"},
        "item": ["stone"]
    },
    "study" : {
        "name" : "--Study--",
        "description" : "The study's books remain untouched.",
        "exits": {"west": "tower"},
        "item": ["bronze key"]
    },
    "underground" : {
        "name" : "--Underground--",
        "description": "The escape tunnels wind and curve.",
        "exits": {"up": "vault", "back": "garden"},
        "item": ["broken sword"]
    }
}
print("LostTemple module imported")
monster_awake = False
monster_room = "hall"
user_HP = 100
monster_HP = 100

def monster_spot():  # decides if monster awakens
    global monster_awake

    if not monster_awake:
        rand = random.randint(1, 3) #needs to be changed
        if rand == 1:
            monster_awake = True
            print("\nThe monster has awakened!")

    return monster_awake


def monster_move(): #once awake, monster roams randomly
    global monster_room
    exits = rooms[monster_room]["exits"]
    direction = random.choice(list(exits)) #randomly uses exits available
    monster_room =  exits[direction]
    if monster_room == new_room:
        print("\nThe monster has attacked!")
        fight()
        if user_HP <= 0 :
            print("User has been eaten.")
            return
    else:
        print("The monster is moving...")


def heal_user(): #heals using flower if item is obtained
    global user_HP
    if user_HP <= 50 and 'flower' in inventory:
        heal = input("User the flower to heal? (Y/N) ").lower().strip()
        if heal == 'y':
            user_HP += 50
            inventory.remove('flower')


def position(): #chooses random position for enchanted rock
    room_keys = list(rooms.keys())
    chosen_key = random.choice(room_keys)
    rooms[chosen_key]["item"].append("enchanted rock")


def fight(): #determines responses if monster attacks
    global monster_HP
    global user_HP
    if 'broken sword' in inventory:
        print("The broken sword defends and snaps!")
        inventory.remove('broken sword')
        monster_HP -= 50
        print(f"Monster HP: {monster_HP}")
    else:
        user_HP -= 50

    if 'fixed sword' in inventory:
        print("The fixed sword defends and weakens!")
        inventory.remove('fixed sword')
        inventory.append('broken sword')
        monster_HP -= 50
        print(f"Monster HP: {monster_HP}")
    else:
        user_HP -= 50

    if monster_HP <= 0:
        print("\nThe monster has been defeated!")
        monster_awake = False
    heal_user()


def start(output):
    print("Start function has been called")  # debugging

    output.insert("end", "Welcome to Lost Temple!\n")
    output.insert("end", rooms["entrance"]["name"] + "\n")
    output.insert("end", rooms["entrance"]["description"] + "\n")
    output.insert("end", "Exits: " + ", ".join(rooms["entrance"]["exits"]))
    print("Start function called")
    # position()


#current_room = "entrance"

def current_details(current_room): #displays details for current room
    room = rooms[current_room]
    print(f"\n {room["name"]}")
    print(f" {room["description"]}")
    print(f"Item: {room["item"] or "none"}\n")
    time.sleep(2)
    print("Exits:", ", ".join(room["exits"]))


def move(current_room): #moves from room to room
    while user_HP > 0:
        global new_room
        if user_HP == 0:
            break
        else:
            direction = input("\nMove in direction: ").lower().strip()
            print(f"Inventory: {inventory}")
            print(f"HP: {user_HP}")


            if direction not in rooms[current_room]["exits"]:
                print("No option available")
                continue
            new_room = rooms[current_room]["exits"][direction]

            if game_finish():
                break

            if (new_room == "vault" and 'bronze key' not in inventory) and (current_room != "underground"):
                print("the vault's door remains closed")
                continue

            if new_room == "underground" and 'candle' not in inventory:
                print("The underground is too dark to see")
                continue

            if monster_spot():
                monster_move()
                if user_HP <= 0:
                    break

            current_room = new_room
            current_details(current_room)

            if not rooms[current_room]["item"] == []:
                item_obtain(current_room)




def game_finish(): #finished game conditions
    if 'treasure' in inventory and new_room == "entrance":
        print("\nTreasure found!")
        print("Game completed")
        return True
    return False

def item_obtain(current_room): #displays option if item is available to get
    while True:
        take = input("Take item(s): (Y/N) ").lower().strip()
        if take == "y":
            item = rooms[current_room]["item"].pop()
            inventory.append(item)
            print("Item obtained")
            break
   #     print(inventory)
            rooms[current_room]["item"] = ""
        elif take == "n":
            print ("Item not taken")
            break
        else:
            print("Invalid input\n")
            continue
    if 'broken sword' in inventory and 'enchanted rock' in inventory:
        merge_item()


def merge_item(): #merges items if conditions are met
    while True:
        print("\nConditions met")
        join = input("Do you want to merge 'broken sword' with 'enchanted rock'? (Y/N) ").lower().strip()
        if join == "y":
            inventory.remove('broken sword')
            inventory.remove('enchanted rock')
            inventory.append('fixed sword')
            print("Items merged")
            break
        if join == "n":
            print("Items not merged")
            break
        else:
            print("Invalid input\n")
            continue


if __name__ == "__main__":
    current_room = "entrance"
    move(current_room)
#move(current_room)
