def ask_choice(prompt, choices):
    """Ask until the player enters one of the listed choices."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in choices:
            return answer
        print("Please choose " + " or ".join(choices) + ".")


def play_adventure():
    print("\nWelcome to the Enchanted Forest!")
    print("You find yourself at a path that splits in two.")
    print("Do you go 'left' toward a glowing cave or 'right' toward a river?")
    path = ask_choice("Choose left or right: ", ["left", "right"])

    if path == "left":
        print("\nInside the cave, you meet a sleepy dragon.")
        choice = ask_choice("Do you 'talk' to it or 'sneak' past? ", ["talk", "sneak"])
        if choice == "talk":
            print("\nThe dragon is friendly! It gives you a sparkling treasure.")
            print("You win - what a lucky adventure!")
        else:
            print("\nYou sneak past quietly and discover a secret garden.")
            print("You win - the garden is full of magical flowers!")
    else:
        print("\nAt the river, you see a small boat and a wooden bridge.")
        choice = ask_choice("Do you take the 'boat' or cross the 'bridge'? ", ["boat", "bridge"])
        if choice == "boat":
            print("\nThe boat carries you safely to a village across the river.")
            print("You win - and the villagers welcome you as a hero!")
        else:
            print("\nThe bridge wobbles, but you make it across to a sunny meadow.")
            print("You win - you found a peaceful place to rest!")


def main():
    while True:
        play_adventure()
        again = ask_choice("\nWould you like to play again? (yes/no): ", ["yes", "no"])
        if again == "no":
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
