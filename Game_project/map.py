import classes as cls
import defs

def create_world():
    # --- DEFINICJA POKOI ---
    scenes = {
        "dark_room": cls.Scene(
            name="Dark Room",
            description="You have awaked in a dark room. You can barely see anything. There is a small line of light beneath, it might be the door.",
            options=[
                cls.Option(
                    text="Walk around the room",
                    result="You walk around and find something small and shiny on the floor. Added 'small key' to inventory!",
                    one_time=True,
                    action=defs.take_key
                ),
                cls.Option(
                    text="Walk to the door and try to unlock it",
                    result="You use the small key to unlock the door. It creaks open!",
                    next_scene="Bathroom",
                    condition=lambda s: "small key" in s["inventory"],
                    action=defs.unlock_door
                ),
                cls.Option(
                    text="Walk to the door (locked)",
                    result="The door is locked. You need a key to open it.",
                    condition=lambda s: "small key" not in s["inventory"]
                ),
                cls.Option(
                    text="Try to break down the door",
                    result="It's too strong! You hurt your shoulder (-1 HP).",
                    action=defs.hurt_shoulder
                )
            ]
        ),
        "Bathroom": cls.Scene(
            name="Bathroom",
            description="You are now in a dimly lit bathroom. There are doors on either side.",
            options=[
                cls.Option(
                    text="Go through the left door",
                    result="You enter a library filled with ancient books.",
                    next_scene="Salon"
                ),
                cls.Option(
                    text="Go through the right door",
                    result="You enter a kitchen with a strange smell.",
                    next_scene="Kitchen"
                )
            ]
        ),
        "Salon": cls.Scene(
            name="Library",
            description="The library is quiet and dusty. You see a mysterious book on a pedestal.",
            options=[
                cls.Option(
                    text="Read the mysterious book",
                    result="The book contains spells and incantations. You feel wiser.",
                    one_time=True,
                    action=defs.read_book
                ),
                cls.Option(
                    text="Return to the hallway",
                    result="You go back to the hallway.",
                    next_scene="Hallway"
                )
            ]
        ),
        "Kitchen": cls.Scene(
            name="Kitchen",
            description="The kitchen is messy and has a strange smell. You see a knife on the counter.",
            options=[
                cls.Option(
                    text="Take the knife",
                    result="You take the knife and add it to your inventory.",
                    one_time=True,
                    action=defs.take_knife
                ),
                cls.Option(
                    text="Return to the hallway",
                    result="You go back to the hallway.",
                    next_scene="Bathroom"
                )
            ]
        ),
        "Hallway": cls.Scene(
            name="Hallway",
            description="You are in a long hallway with doors on either side.",
            options=[
                cls.Option(
                    text="Go to the left door",
                    result="You enter a library filled with ancient books.",
                    next_scene="Salon"
                ),
                cls.Option(
                    text="Go to the right door",
                    result="You enter a kitchen with a strange smell.",
                    next_scene="Kitchen"
                )
            ]
        ),
        "Storage Shed": cls.Scene(
            name="Storage Shed",
            description="You are in a small storage shed. There are various tools and supplies here.",
            options=[
                cls.Option(
                    text="Search the shed",
                    result="You find a flashlight and add it to your inventory.",
                    one_time=True,
                    action=defs.take_flashlight
                ),
                cls.Option(
                    text="Return to the hallway",
                    result="You go back to the hallway.",
                    next_scene="Hallway"
                )
            ]
        ),
        "Garden": cls.Scene(
            name="Garden",
            description="You are in a beautiful garden with flowers and a fountain.",
            options=[
                cls.Option(
                    text="Sit by the fountain",
                    result="You sit by the fountain and feel relaxed."
                ),
                cls.Option(
                    text="Return to the hallway",
                    result="You go back to the hallway.",
                    next_scene="Hallway"
                )
            ]
        ),
        "Signpost": cls.Scene(
            name="Signpost",
            description="You are at a signpost with directions to various locations.",
            options=[
                cls.Option(
                    text="Go to the library",
                    result="You follow the sign and enter the library.",
                    next_scene="Salon"
                ),
                cls.Option(
                    text="Go to the kitchen",
                    result="You follow the sign and enter the kitchen.",
                    next_scene="Kitchen"
                ),
                cls.Option(
                    text="Go to the garden",
                    result="You follow the sign and enter the garden.",
                    next_scene="Garden"
                )
            ]
        ),

        "Road to the Forest": cls.Scene(
            name="Road to the Forest",
            description="You are on a road leading to a dense forest.",
            options=[
                cls.Option(
                    text="Enter the forest",
                    result="You venture into the forest. It's dark and eerie.",
                    next_scene="Forest"
                ),
                cls.Option(
                    text="Return to the signpost",
                    result="You go back to the signpost.",
                    next_scene="Signpost"
                )
            ]
        ),
        "Forest": cls.Scene(
            name="Forest",
            description="You are at the beginning of the forest. The trees are tall and the light is dim. You can see the observation tower on the right and on the left something that might be a forester's lodge.",
            options=[
                cls.Option(
                    text="Go to the observation tower",
                    result="You make your way to the observation tower.",
                    next_scene="ObservationTower"
                ),
                cls.Option(
                    text="Go to the forester's lodge",
                    result="You head towards the forester's lodge.",
                    next_scene="ForestersLodge"
                ),
                cls.Option(
                    text="Go deeper into the forest",
                    result="You venture further into the forest.",
                    next_scene="DeepForest"
                ),
                cls.Option(
                    text="Return to the road",
                    result="You go back to the road.",
                    next_scene="Road to the Forest"
                )
            ]
        ),
        "ObservationTower": cls.Scene(
            name="ObservationTower",
            description="You are at the observation tower. You can see the some of the forest from here. As it is too dark to see anything special",
            options=[
                cls.Option(
                    text="Return to the forest",
                    result="You go back to the Forest.",
                    next_scene="Forest"
                )
            ]
        ),
        "ForestersLodge": cls.Scene(
            name="Forester's Lodge",
            description="You are at the forester's lodge. It's a small cabin with a warm fire burning inside.",
            options=[
                cls.Option(
                    text="Return to the forest",
                    result="You go back to the Forest.",
                    next_scene="Forest"
                ),
                cls.Option(
                    text="Search the lodge",
                    result="You find some useful supplies in the lodge.",
                    one_time=True,
                    action=defs.search_lodge
                ),
                cls.Option(
                    text="Go to sleep on the bed",
                    result="You go to sleep on the bed.",
                    one_time=True,
                    action=defs.sleep_in_lodge
                ),
                cls.Option(
                    text="Go deeper into the forest",
                    result="You venture further into the forest.",
                    next_scene="DeepForest"
                )
            ]
        ),
        "DeepForest": cls.Scene(
            name="Deep Forest",
            description="You are deep in the forest. The trees are thick. You can hear strange noises around you. You can see a path leading to a something that looks like a cave but you are not sure in this light",
            options=[
                cls.Option(
                    text="Return to the forest entrance",
                    result="You go back to the Forest.",
                    next_scene="Forest"
                ),
                cls.Option(
                    text="Explore the cave",
                    result="You venture further into the forest.",
                    next_scene="Cave"
                ),
                cls.Option(
                    text="Go back to the forests lodge",
                    result="You go back to the forester's lodge.",
                    next_scene="ForestersLodge"
                )

            ]
        ),
        "Cave": cls.Scene(
            name="Cave",
            description="You are in a dark cave. The air is damp and you can hear the sound of dripping water. You can smell something strange in the air. After few seconds, you start hearing something big coming your way. IT'S A F**ING BEAR! RUN FOR YOUR LIFE!",
            options=[
                cls.Option(
                    text="Run for your life",
                    result="You run as fast as you can, but the bear is too fast. It catches up to you and mauls you. You die in tremendous pain. Game over.",
                    next_scene="GameOver",
                    action=defs.GameOver
                ),
                cls.Option(
                    text="Try to fight the bear",
                    result="You take a rock that you found near the entrance and try to hit the bear.",
                    next_scene="DeepCave",
                    action=defs.throwing_rock
                )
            ]
        ),

        "Fields": cls.Scene(
            name="Fields",
            description="You are in a vast field of grass. The sun is shining and the air is fresh.",
            options=[
                cls.Option(
                    text="Enter the town",
                    result="You arrive at the town. It's bustling with activity.",
                    next_scene="Town"
                ),
                cls.Option(
                    text="Return to the signpost",
                    result="You go back to the signpost.",
                    next_scene="Signpost"
                ),
                cls.Option(
                    text= "Go to the forest",
                    result= "You go to the forest.",
                    next_scene="Forest"
                )
            ]
        ),

        "Road to the Town": cls.Scene(
            name="Road to the Town",
            description="You are on a road leading to a small town.",
            options=[
                cls.Option(
                    text="Enter the town",
                    result="You arrive at the town. It's bustling with activity.",
                    next_scene="Town"
                ),
                cls.Option(
                    text="Return to the signpost",
                    result="You go back to the signpost.",
                    next_scene="Signpost"
                ),
                cls.Option(
                    text= "Go to the fields",
                    result= "You go to the fields.",
                    next_scene="Fields"
                )
            ]
        ),
        "Town": cls.Scene(
            name="Town",
            description="You are in a small town. There is a shop, a small church and houses around you.",
            options=[
                cls.Option(
                    text="Visit the shop",
                    result="You enter the shop and see various items for sale.",
                    next_scene="Shop"
                ),
                cls.Option(
                    text="Talk to the drunk guy in the town square",
                    result="You talk to the drunk guy and learn about the town's history.",
                    next_scene="Town",
                    one_time=True,
                    action=defs.talk_to_drunk_guy
                ),
                cls.Option(
                    text="Visit the church",
                    result="You enter the church and see a beautiful altar.",
                    next_scene="Church"
                ),
                cls.Option(
                    text="Knock to the door of the house with a red roof",
                    result="You knock on the door and a friendly villager invites you in.",
                    next_scene="RedRoofHouse"
                ),
                cls.Option(
                    text="Knock to the door of the house with a blue roof",
                    result="You knock on the door and a friendly villager invites you in.",
                    next_scene="BlueRoofHouse"
                ),
                cls.Option(
                    text="Knock to the door of the house with a white roof",
                    result="You knock on the door and a friendly villager invites you in.",
                    next_scene="WhiteRoofHouse"
                ),
                cls.Option(
                    text="Return to the road",
                    result="You go back to the road.",
                    next_scene="Road to the Town"
                )
            ]
        ),
        "Shop": cls.Scene(
            name="Shop",
            description="You are in a small shop. There are various items for sale.",
            options=[
                cls.Option(
                    text="Buy a health potion",
                    result="You buy a health potion and add it to your inventory.",
                    one_time=True,
                    action=defs.buy_health_potion
                ),
                cls.Option(
                    text="Return to the town square",
                    result="You go back to the town square.",
                    next_scene="Town"
                )
            ]
        ),
        "Church": cls.Scene(
            name="Church",
            description="You are in a small church. It's quiet and peaceful.",
            options=[
                cls.Option(
                    text="Pray at the altar",
                    result="You pray at the altar and feel a sense of calm.",
                    one_time=True,
                    action=defs.pray_at_altar
                ),
                cls.Option(
                    text="Return to the town square",
                    result="You go back to the town square.",
                    next_scene="Town"
                )
            ]
        ),
        "RedRoofHouse": cls.Scene(
            name="Red Roof House",
            description="You are in a cozy house with a red roof. A friendly villager greets you.",
            options=[
                cls.Option(
                    text="Talk to the villager",
                    result="You have a pleasant conversation with the villager.",
                    one_time=True,
                    action=defs.talk_to_red_roof_villager
                ),
                cls.Option(
                    text="Return to the town square",
                    result="You go back to the town square.",
                    next_scene="Town"
                )
            ]
        ),
        "BlueRoofHouse": cls.Scene(
            name="Blue Roof House",
            description="You are in a cozy house with a blue roof. A friendly villager greets you.",
            options=[
                cls.Option(
                    text="Talk to the villager",
                    result="You have a pleasant conversation with the villager.",
                    one_time=True,
                    action=defs.talk_to_blue_roof_villager
                ),
                cls.Option(
                    text="Return to the town square",
                    result="You go back to the town square.",
                    next_scene="Town"
                )
            ]
        ),
        "WhiteRoofHouse": cls.Scene(
            name="White Roof House",
            description="You are in a cozy house with a white roof. A friendly villager greets you.",
            options=[
                cls.Option(
                    text="Talk to the villager",
                    result="You have a pleasant conversation with the villager.",
                    one_time=True,
                    action=defs.talk_to_white_roof_villager
                ),
                cls.Option(
                    text="Return to the town square",
                    result="You go back to the town square.",
                    next_scene="Town"
                )
            ]
        ),

        "Road to the lake": cls.Scene(
            name="Road to the Lake",
            description="You are on a road leading to a serene lake.",
            options=[
                cls.Option(
                    text="Approach the lake",
                    result="You reach the lake and feel peaceful.",
                    next_scene="Lake"
                ),
                cls.Option(
                    text="Return to the signpost",
                    result="You go back to the signpost.",
                    next_scene="Signpost"
                )
            ]
        ),
        "Fields 2": cls.Scene(
            name="Fields 2",
            description="You are in a vast field with tall grass.",
            options=[
                cls.Option(
                    text="Explore the field",
                    result="You explore the field and find some interesting plants.",
                    next_scene="Fields 2"
                ),
                cls.Option(
                    text="Return to the town square",
                    result="You go back to the town square.",
                    next_scene="Town"
                )
            ]
        ),
        "Hills": cls.Scene(
            name="Hills",
            description="You are on a hill overlooking the town. The view is breathtaking.",
            options=[
                cls.Option(
                    text="Climb down to the town",
                    result="You climb down and return to the town square.",
                    next_scene="Town"
                ),
                cls.Option(
                    text="Return to the signpost",
                    result="You go back to the signpost.",
                    next_scene="Signpost"
                )
            ]
        ),
        "Western shore of the Lake": cls.Scene(
            name="Western shore of the Lake",
            description="You are on the western shore of the lake, enjoying the tranquil atmosphere.",
            options=[
                cls.Option(
                    text="Return to the road",
                    result="You go back to the road.",
                    next_scene="Road to the lake"
                )
            ]
        ),
        "Pier": cls.Scene(
            name="Pier",
            description="You are on a wooden pier extending over the lake. The water below is calm and clear.",
            options=[
                cls.Option(
                    text="Return to the road",
                    result="You go back to the road.",
                    next_scene="Road to the lake"
                ),
                cls.Option(
                    text="Look around the lake",
                    result="You look around the lake and see some interesting sights.",
                    next_scene="Pier",
                    one_time=True,
                    action=defs.look_around_lake,
                    viewed=True,
                ),
                cls.Option(
                    text="Sit on the pier, with your legs hanging over the edge and enjoy the view",
                    result="You sit on the pier and enjoy the view.",
                    next_scene="Pier",
                    one_time=True,
                    action=defs.sit_on_pier
                )
            ]
        ),
        "Cave by the lake": cls.Scene(
            name="Cave by the Lake",
            description="You are in a cave by the lake. It's dark and you can hear the sound of water dripping.",
            options=[
                cls.Option(
                    text="Go deeper into the cave",
                    result="You go deeper into the cave.",
                    next_scene="Cave by the lake",
                    condition=lambda s: "Pier" in s.visited_scenes
                )
            ]
        ),



    }
    return scenes