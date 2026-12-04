def start_new_game():
    print("Starting a new game...")
    # Add logic to initialize a new game here
    health = 100
    inventory = []
    visited_scenes = set()
    return health, inventory, visited_scenes

def check_health(health):
    if health <= 0:
        print("You have died. Game over.")
        return False
    return True

def check_inventory(inventory):
    if not inventory:
        print("Your inventory is empty.")
    else:
        print("Your inventory contains:")
        for item in inventory:
            print(f"- {item}")

def take_key(s):
    s["inventory"].append("small key")
    check_inventory(s["inventory"])

def unlock_door(s):
    s["inventory"].remove("small key")

def hurt_shoulder(s):
    s["health"] -= 1
    check_health(s["health"])

def look_around_lake(s):
    print("You look around the lake and see a small key on the ground.")
    s["visited_scenes"].add("Lake")