"""ORIFICE - text prototype"""

PLACES = {
    "second_home": {
        "name": "Second Home",
        "description": "TODO: describe this place.",
        "exits": {"north": "glowfield"},
    },
    "glowfield": {
        "name": "Glowfield",
        "description": "TODO: describe this place.",
        "exits": {"south": "second_home", "east": "center"},
    },
    "center": {
        "name": "Center",
        "description": "TODO: describe this place.",
        "exits": {"west": "glowfield", "north": "tribbethere",
                  "east": "hungervine", "south": "thorns"},
    },
    "tribbethere": {
        "name": "Tribbethere",
        "description": "TODO: describe this place.",
        "exits": {"south": "center"},
    },
    "hungervine": {
        "name": "Hungervine",
        "description": "TODO: describe this place.",
        "exits": {"west": "center", "east": "wakeland"},
    },
    "thorns": {
        "name": "Thorns",
        "description": "TODO: describe this place.",
        "exits": {"north": "center"},
    },
    "wakeland": {
        "name": "Wakeland",
        "description": "TODO: describe this place.",
        "exits": {"west": "hungervine"},
    },
}


def describe(place_id):
    place = PLACES[place_id]
    print(f"\n== {place['name']} ==")
    print(place["description"])
    print("Exits:", ", ".join(place["exits"]))


def main():
    here = "second_home"
    describe(here)
    while True:
        command = input("\n> ").strip().lower()
        if command in ("quit", "q"):
            break
        elif command in ("look", "l"):
            describe(here)
        elif command.startswith("go "):
            direction = command[3:]
            if direction in PLACES[here]["exits"]:
                here = PLACES[here]["exits"][direction]
                describe(here)
            else:
                print("You can't go that way.")
        else:
            print("Commands: look, go <direction>, quit")


if __name__ == "__main__":
    main()
