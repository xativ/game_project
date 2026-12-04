import classes as cls
import defs
import time
import map

print("Loading data...")
time.sleep(1)
print("Data loaded successfully.")
print("Welcome to the game!")
time.sleep(2)

while True:
    try:
        game = input("Do you want to start a new game? (write 'new', or 'q' to quit): ")
        if game.lower() == "new":
            health, inventory = defs.start_new_game()
            time.sleep(0.5)
            print("New game started.")
            break
        elif game.lower() == "q":
            print("Quitting the game.")
            exit()
        else:
            raise ValueError("Invalid input for game start.")
    except Exception as e:
        print(f"An error occurred: {e}")

name = input("What is your name? ")
print(f"Your health: {health}")
defs.check_health(health)
defs.check_inventory(inventory)
time.sleep(0.5)
print("You can add items to your inventory as you progress in the game.")
time.sleep(0.5)
print("Good luck on your adventure!")
time.sleep(2)

# --- ŁĄCZYMY TWOJE ZMIENNE ZE STANEM GRY ---
state = {
    "name": name,
    "health": health,
    "inventory": inventory
}

# --- SILNIK GRY ---
current_scene = "dark_room"

while current_scene is not None:
    if state["health"] <= 0:
        print("\nYou lost all your health. GAME OVER.")
        break

    scene = map.scenes[current_scene]
    print(f"\n--- {scene.name.upper()} ---")
    print(scene.description)

    available_options = [
        o for o in scene.options
        if not (o.one_time and o.used) and (o.condition is None or o.condition(state))
    ]

    if not available_options:
        print("\nTHE END.")
        break

    for i, opt in enumerate(available_options, 1):
        print(f"{i}. {opt.text}")

    choice = input("\nChoose an option number: ")
    if not choice.isdigit() or not (1 <= int(choice) <= len(available_options)):
        print("Invalid action. Please choose a valid number.")
        continue

    selected = available_options[int(choice) - 1]
    time.sleep(0.5)
    print(f"\n> {selected.result}")

    selected.used = True
    if selected.action:
        selected.action(state)

    if selected.next_scene:
        current_scene = selected.next_scene