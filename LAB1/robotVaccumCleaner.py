rooms = {
    "A": input("Enter status of room A (Dirty/Clean): "),
    "B": input("Enter status of room B (Dirty/Clean): ")
}

position = input("Enter robot position (A/B): ")

while True:
    print("\nRobot is at", position)

    if rooms[position].lower() == "dirty":
        print("Action: Suck")
        rooms[position] = "Clean"

    elif position == "A":
        print("Action: Move Right")
        position = "B"

    else:
        print("Action: Move Left")
        position = "A"

    if rooms["A"].lower() == "clean" and rooms["B"].lower() == "clean":
        print("Both rooms are clean!")
        break