def get_player_choice(num_choices):
    """Prompts the player to select an answer and validates their input.

    It'll ask the player to enter a letter corresponding to one
    of the displayed answer choices until a valid selection is made.
    Converts the validated letter into a zero-based index.

    Args:
        num_choices (int): The number of available answer choices that're to
        the player.

    Returns:
        int: The zero based index of whatever answer the player's selected.

    Side Effects:
        It reads input from the terminal and prints error messages for
        invalid entries.

    Primary Author:
        Rocco Lilli.
    """
    valid_letters = [chr(ord("A") + i) for i in range(num_choices)]

    while True:
        raw_choice = input(f"Enter your answer ({', '.join(valid_letters)}): ").strip().upper()
        if raw_choice in valid_letters:
            return valid_letters.index(raw_choice)
        print(f"Invalid entry. Please type one of: {', '.join(valid_letters)}")
