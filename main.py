"""
Project 09: Text-Based Adventure Game
Python 3.10+

Story: Explore the forgotten Moonstone Manor, collect useful items,
solve simple puzzles, and choose how the adventure ends.
"""

ROOMS = {
    "entrance": {
        "name": "Entrance Hall",
        "description": (
            "You stand inside Moonstone Manor. Dust covers the floor and "
            "an old sign says: 'Find the Moonstone before midnight.'"
        ),
        "exits": {"north": "library", "east": "kitchen", "west": "garden"},
        "items": ["map"],
    },
    "library": {
        "name": "Old Library",
        "description": (
            "Tall bookshelves surround you. A loose book hides a small brass key."
        ),
        "exits": {"south": "entrance", "east": "workshop"},
        "items": ["brass key"],
    },
    "kitchen": {
        "name": "Kitchen",
        "description": (
            "Broken plates lie on the floor. A working lantern is on the table."
        ),
        "exits": {"west": "entrance", "down": "cellar"},
        "items": ["lantern"],
    },
    "garden": {
        "name": "Overgrown Garden",
        "description": (
            "The garden is full of weeds. Near a stone fountain you notice "
            "a strange silver coin."
        ),
        "exits": {"east": "entrance", "north": "observatory"},
        "items": ["silver coin"],
    },
    "workshop": {
        "name": "Workshop",
        "description": (
            "Tools and old machines fill the room. A heavy iron gear rests "
            "under the workbench."
        ),
        "exits": {"west": "library", "down": "cellar"},
        "items": ["iron gear"],
    },
    "cellar": {
        "name": "Dark Cellar",
        "description": (
            "The cellar is dark and cold. You can barely see a locked metal "
            "door and a narrow passage."
        ),
        "exits": {"up": "kitchen", "north": "vault_door", "east": "tunnel"},
        "items": [],
    },
    "tunnel": {
        "name": "Underground Tunnel",
        "description": (
            "A damp tunnel runs beneath the manor. Strange marks cover its walls."
        ),
        "exits": {"west": "cellar", "north": "observatory"},
        "items": [],
    },
    "observatory": {
        "name": "Observatory",
        "description": (
            "A telescope points toward the moon. A circular slot is set into "
            "the stone desk."
        ),
        "exits": {"south": "garden", "west": "tunnel", "down": "cellar"},
        "items": [],
    },
    "vault_door": {
        "name": "Vault Entrance",
        "description": (
            "You have reached the vault entrance. Beyond the door, the Moonstone "
            "is waiting."
        ),
        "exits": {"south": "cellar", "north": "treasure_room"},
        "items": [],
    },
    "treasure_room": {
        "name": "Moonstone Chamber",
        "description": (
            "The Moonstone glows on a pedestal. You have found the treasure!"
        ),
        "exits": {},
        "items": [],
    },
}

# The world map is kept separate from the functions that run the game.
INITIAL_STATE = {
    "room": "entrance",
    "inventory": [],
    "flags": {
        "vault_unlocked": False,
        "secret_path_open": False,
        "coin_placed": False,
        "game_over": False,
    },
    "ending": None,
}


def describe_room(state):
    """Show the current room, its exits, and available items."""
    room = ROOMS[state["room"]]
    print(f"\n== {room['name']} ==")
    print(room["description"])

    if room["items"]:
        print("You can see: " + ", ".join(room["items"]))
    else:
        print("There are no items to collect here.")

    exits = ", ".join(room["exits"].keys()) or "none"
    print("Exits: " + exits)

    if state["room"] == "cellar" and state["flags"]["vault_unlocked"]:
        print("The northern vault door is now unlocked.")
    if state["room"] == "observatory" and state["flags"]["secret_path_open"]:
        print("A hidden staircase has appeared beneath the telescope.")


def show_inventory(state):
    """Display the items currently carried by the player."""
    if state["inventory"]:
        print("Inventory: " + ", ".join(state["inventory"]))
    else:
        print("Your inventory is empty.")


def take_item(state, item_name):
    """Move an item from the current room into the player's inventory."""
    room_items = ROOMS[state["room"]]["items"]
    item_name = item_name.lower()

    if item_name in room_items:
        room_items.remove(item_name)
        state["inventory"].append(item_name)
        return f"You picked up the {item_name}."
    return "That item is not available in this room."


def use_item(state, item_name):
    """Use an inventory item to solve a puzzle or unlock a route."""
    item_name = item_name.lower()
    if item_name not in state["inventory"]:
        return "You do not have that item. Check your inventory."

    room = state["room"]

    if item_name == "brass key" and room == "cellar":
        state["flags"]["vault_unlocked"] = True
        return "The brass key turns. The northern vault door unlocks!"

    if item_name == "lantern" and room == "cellar":
        return "The lantern lights the cellar. You notice the vault door clearly."

    if item_name == "iron gear" and room == "observatory":
        state["flags"]["secret_path_open"] = True
        return (
            "You fit the iron gear into the telescope mechanism. A hidden "
            "staircase opens beneath the desk!"
        )

    if item_name == "silver coin" and room == "observatory":
        state["flags"]["coin_placed"] = True
        return (
            "The coin fits into the circular slot. A soft voice asks you to "
            "choose knowledge over treasure."
        )

    if item_name == "map":
        return (
            "The map shows the manor: Entrance connects to the Library, Kitchen "
            "and Garden. The Workshop is beyond the Library; the Cellar is below "
            "the Kitchen and Workshop; the Tunnel and Observatory lead toward "
            "the hidden parts of the manor."
        )

    return "Nothing happens here. Try using that item in another room."


def move_player(state, direction):
    """Move in a direction if the exit exists and its puzzle is solved."""
    direction = direction.lower()
    current_room = ROOMS[state["room"]]
    target = current_room["exits"].get(direction)

    if target is None:
        return "You cannot go that way."

    if target == "vault_door" and not state["flags"]["vault_unlocked"]:
        return "The vault door is locked. Find the brass key and use it in the cellar."

    if target == "treasure_room":
        if not state["flags"]["vault_unlocked"]:
            return "The vault is still locked."
        state["room"] = target
        state["game_over"] = True
        state["ending"] = "win"
        return (
            "You enter the Moonstone Chamber and take the glowing Moonstone. "
            "ENDING 1: TREASURE FOUND — You escaped with the manor's treasure!"
        )

    state["room"] = target
    return ROOMS[target]["description"]


def check_secret_ending(state):
    """Trigger the secret ending when the hidden route is opened and explored."""
    if (
        state["room"] == "observatory"
        and state["flags"]["secret_path_open"]
        and state["flags"]["coin_placed"]
    ):
        state["game_over"] = True
        state["ending"] = "secret"
        return (
            "The silver coin shines as the hidden staircase opens. You discover "
            "the Moonstone's history and become the manor's new guardian. "
            "ENDING 2: SECRET GUARDIAN — You chose knowledge over riches!"
        )
    return None


def show_help():
    """Print the commands supported by the game."""
    print(
        "\nCommands:\n"
        "  go north       - move in a direction\n"
        "  take key       - collect an item (use its full name if needed)\n"
        "  use key        - use an item from your inventory\n"
        "  look           - describe the current room\n"
        "  inventory      - show collected items\n"
        "  help           - show these instructions\n"
        "  quit           - leave the adventure"
    )


def process_command(state, command):
    """Parse one command and return a response string."""
    parts = command.lower().strip().split()
    if not parts:
        return "Please enter a command. Type 'help' to see the options."

    verb = parts[0]
    noun = " ".join(parts[1:])

    if verb == "go" and noun:
        return move_player(state, noun)
    if verb == "take" and noun:
        return take_item(state, noun)
    if verb == "use" and noun:
        response = use_item(state, noun)
        secret_message = check_secret_ending(state)
        return secret_message or response
    if verb == "look":
        describe_room(state)
        return ""
    if verb == "inventory":
        show_inventory(state)
        return ""
    if verb == "help":
        show_help()
        return ""
    if verb == "quit":
        state["game_over"] = True
        state["ending"] = "quit"
        return (
            "You leave Moonstone Manor without solving its mystery. "
            "ENDING 3: ADVENTURE ABANDONED — The Moonstone remains hidden."
        )

    return "I do not understand that command. Type 'help' for instructions."


def main():
    """Run the adventure game."""
    # Reset room items for a fresh playthrough.
    ROOMS["entrance"]["items"] = ["map"]
    ROOMS["library"]["items"] = ["brass key"]
    ROOMS["kitchen"]["items"] = ["lantern"]
    ROOMS["garden"]["items"] = ["silver coin"]
    ROOMS["workshop"]["items"] = ["iron gear"]

    state = {
        "room": INITIAL_STATE["room"],
        "inventory": [],
        "flags": {
            "vault_unlocked": False,
            "secret_path_open": False,
            "coin_placed": False,
            "game_over": False,
        },
        "ending": None,
    }

    print("=" * 58)
    print("                 MOONSTONE MANOR")
    print("              A TEXT-BASED ADVENTURE")
    print("=" * 58)
    print(
        "\nYour goal is to explore the manor, find useful objects, "
        "and discover the mystery of the Moonstone."
    )
    print("Type 'help' if you need a list of commands.")
    describe_room(state)

    while not state["game_over"]:
        command = input("\n> ")
        response = process_command(state, command)
        if response:
            print(response)

    print("\nThanks for playing Moonstone Manor!")


if __name__ == "__main__":
    main()
