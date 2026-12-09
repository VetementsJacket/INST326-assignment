import random
import json
import sys

DIFFICULTIES = ["easy", "medium", "hard"]


class Player:
    """Represents the player and manages their progression throughout
    the RPG game.

    Tracks the player's current difficulty tier and the health of
    the boss they are fighting. Processes the player's answers to
    determine whether they should advance to another difficulty tier,
    remain at their current tier, or move backward. Also determines
    when the player has defeated the final boss.

    Attributes:
        difficulty (str): The player's current difficulty tier
            ("easy", "medium", or "hard").
        boss_health (int): The remaining health of the current boss
            (begins at 3).
        status (str): The current game status ("playing" or "victory").

    Primary Author:
        Hassen Said.
    """

    def __init__(self, starting_difficulty="easy"):
        if starting_difficulty not in DIFFICULTIES:
            raise ValueError("Invalid difficulty level.")
        self.difficulty = starting_difficulty
        self.boss_health = 3
        self.status = "playing"

    def is_game_over(self):
        """Reports whether the player has reached the victory status.


        Returns:
            bool: True if status is "victory", otherwise False.

        Primary Author:
            Hassen Said.
        """
        return self.status == "victory"

    def update_player_progress(self, correct):
        """Processes the player's latest answer and updates their progression.

        Correct answers reduce the current boss's health by 1.
        Incorrect answers drop the player down one difficulty tier
        and reset the boss's health. Defeating a boss (health reaches
        0) advances the player to the next tier, or triggers the
        victory message if already on the final tier.


        Args:
            correct (bool): Whether the player's answer was correct.

        Returns:
            str: The updated game status, either "playing" or "victory".

        Side Effects:
            Updates self.difficulty, self.boss_health, and self.status.
            Prints progress messages to the terminal.

        Primary Author:
            Hassen Said.
        """
        if not isinstance(correct, bool):
            raise ValueError("Correct must be True or False.")

        current_tier = DIFFICULTIES.index(self.difficulty)

        if correct:
            self.boss_health -= 1
            print("Correct! Boss took 1 damage.")

            if self.boss_health == 0:
                if current_tier == len(DIFFICULTIES) - 1:
                    print("Congratulations! You defeated the final boss!")
                    self.status = "victory"
                    return self.status

                self.difficulty = DIFFICULTIES[current_tier + 1]
                self.boss_health = 3
                print(f"Boss defeated! Advancing to {self.difficulty}.")
        else:
            print("Incorrect answer!")

            if current_tier > 0:
                self.difficulty = DIFFICULTIES[current_tier - 1]
                print(f"Moving back to {self.difficulty}.")
            else:
                print("Already at the easiest difficulty (aka Rock Bottom).")

            self.boss_health = 3

        print(f"Difficulty: {self.difficulty}")
        print(f"Boss Health: {self.boss_health}/3")
        self.status = "playing"
        return self.status


class QuestionManager:
    """Manages the question bank and multiple-choice questions
    throughout the game.

    Handles loading and validating the external question bank,
    selecting questions based on the player's current difficulty
    tier, preventing previously presented questions from appearing
    again, and randomizing multiple-choice answers.

    Attributes:
        question_bank (list): The collection of available questions.
        question_history (set): Identifiers of questions that have
            already been presented to the player.

    Primary Authors:
        Mario Chacon, Deivy Casso, and Rocco Lilli.
    """

    def __init__(self):
        self.question_bank = []
        self.question_history = set()

    def load_questions(self, file_path):
        """Loads in the external question bank file.
    
    Official Group Description:
        Opens the specified question bank file and parses its contents into 
        python objects so that the game can access and process the stored 
        programming questions.
        
    Personal Notes:
        This code was pretty simple, it just loads the json file of questions, 
        and lists them under self.questions. It also has some error codes, 
        if the provided file cannot be found, or its not a JSON file in the 
        right format.

    Args:
        file_path(str): The location of the external question bank file.
        
    Returns:
        list: The collection of questions loaded from the file.
        
    Raises:
        FileNotFoundError: If the specified file cannot be located.
        json.JSONDecodeError: If the file contains invalid JSON data.
        
    Primary Author:
        Rocco Lilli
        """
        try:
            with open(file_path, 'r') as file:
                self.question_bank = json.load(file)
                return self.question_bank
        except FileNotFoundError:
            print(f"Error: The file {file_path} could not be found.")
            raise
        except json.JSONDecodeError:
            print(f"Error: File {file_path} cannot be parsed, invalid JSON format.")
            raise

    def question_validator(self):
        """ Checks question bank for missing or invalid information.
    
    Explanation by Group:
        
    Iterates through every question entry to ensure that all required keys and 
    information are present. If invalid info is encountered, raises a 
    descriptive exception explaining the problem so that invalid data does not 
    cause errors during gameplay.
    
    Personal Notes (Rocco Lilli):
    
    Essentially, it takes the list that the JSON file was converted to in the 
    last function I made, and pushes it through this system. I broke the 
    questions down into obvious typical categories, ID to identify which 
    question we were on, difficulty, category, question, answer. If any of those
    are formatted incorrectly, the question bank won't be accepted, and it will 
    point the user to the exact index that their bank failed at.
        
    There are definetly multiple ways to do this, but I always think that 
    listing everything out piece by piece is easiest for me to comprehend. 
    Although I know that it is a headache for some that prefer more efficient 
    ways of doing things, haha.
    
    Args:
        questions (list): list of questions to be validated.
    
    Returns:
        bool: True if all entries pass validation.
    
    Raises:
        ValueError: If a question contains invalid information.
        KeyError: If a question is missing one of the specified keys.
    
    Primary Author:
        Rocco Lilli
        """
        questions = self.question_bank

        if not isinstance(questions, list):
            raise ValueError("Questions must be in list format.")

        if len(questions) == 0:
            raise ValueError("Looks like the question bank is empty! Add some questions!")

        needed_keys = {"id", "question", "diff", "category", "ans", "wrong"}
        difficulties = {"easy", "medium", "hard"}

        for index, entry in enumerate(questions):
            if not isinstance(entry, dict):
                raise ValueError(f"Each question must be a dictionary. Error at index {index}")
            missing_keys = needed_keys - entry.keys()
            if missing_keys:
                raise KeyError(f"Missing keys: {missing_keys}. Error at index {index}.")
            if not isinstance(entry["id"], int):
                raise ValueError(f"Question ID must be an integer. Error at index {index}.")
            if not isinstance(entry["question"], str):
                raise ValueError(f"Question text must be a string. Error at index {index}.")
            if entry["diff"] not in difficulties:
                raise ValueError(f"Difficulty must be one of {difficulties}. Error at index {index}.")
            if not isinstance(entry["category"], str):
                raise ValueError(f"Category must be a string. Error at index {index}.")
            if not isinstance(entry["ans"], str):
                raise ValueError(f"Answer must be a string. Error at index {index}.")

        return True

    def filter_questions(self, difficulty):
        """Filters the main question bank according to the player's
        current difficulty tier.

        Personal Notes (Mario Chacon):
            When I started this function I was so stumped, until I realized how
            easy it was, before it was like 10 lines or something like that,
            now its 1.

        Args:
            difficulty (str): The player's current difficulty tier.

        Returns:
            list: Questions matching the specified difficulty level.

        Primary Author:
            Mario Chacon.
        """
        return [q for q in self.question_bank if q["diff"] == difficulty]

    def select_random_question(self, filtered_questions):
        """Removes questions that the players saw before and then selects a 
        randomquestion from the remaining available ones.

        
        Args:
            filtered_questions (list): Questions matching the player's
                current difficulty tier.

        Returns:
            dict: A randomly selected question not previously
                presented, or None if no valid questions remain.

        Side Effects:
            Adds the selected question's identifier to the question
            history.

        Primary Author:
            Mario Chacon.
        """
        unused_questions = [q for q in filtered_questions if q["id"] not in 
        self.question_history]
        if not unused_questions:
            return None

        chosen = random.choice(unused_questions)
        self.question_history.add(chosen["id"])
        return chosen

    def shuffle_answers(self, correct_answer, incorrect_answers):
        """Randomizes the display order of multiple choice answers.

         It combines the correct answer with all other incorrect answer choices
        into a single list. Then it utilizes a randomization process to shuffle
        the positions of the answers so that players aren't able to just 
        memorize the correct answer's letter or position.

        
        Args:
            correct_answer (str): The correct answer to the question.
            incorrect_answers (list): A collection of incorrect answers.

        Returns:
            list: A shuffled list containing the correct answer and
                all incorrect answer choices.

        Primary Author:
            Deivy Casso.
        """
        if not isinstance(correct_answer, str) or correct_answer == "":
            raise ValueError("Correct answer has to be a non empty string.")

        if not isinstance(incorrect_answers, list) or len(incorrect_answers) == 0:
            raise ValueError("Incorrect answers have to be a non empty list.")

        answers = [correct_answer]

        for answer in incorrect_answers:
            if not isinstance(answer, str) or answer == "":
                raise ValueError("All answers must be non empty strings.")
            if answer in answers:
                raise ValueError("No duplicate answers.")
            answers.append(answer)

        random.shuffle(answers)
        return answers

    def find_correct_index(self, shuffled_answers, correct_answer):
        """Finds and records the correct answer's position after shuffling.

        
        Args:
            shuffled_answers (list): The randomized collection of answers.
            correct_answer (str): The correct answer to the question.

        Returns:
            int: The index position of the correct answer.

        Raises:
            ValueError: If the correct answer cannot be found.

        Primary Author:
            Deivy Casso.
        """
        if not isinstance(shuffled_answers, list):
            raise ValueError("Shuffled answers have to be a list.")

        for index, answer in enumerate(shuffled_answers):
            if answer == correct_answer:
                return index

        raise ValueError("Correct answer wasn't found in the shuffled list.")


def display_question(question_number, question_text, shuffled_answers):
    """Displays a question and its shuffled multiple-choice answers.

    It formats and then prints the question text along with each answer choice
    labeled with a letter from A-D so the player can select one
    from the terminal.


    Args:
        question_number (int): The number of the question in the
            current sequence, used for display purposes only.
        question_text (str): The text of the question being asked.
        shuffled_answers (list): The randomized list of answer choices.

    Returns:
        None.

    Side Effects:
        It prints the question and answer choices to the terminal.

    Primary Author:
        Mario Chacon.
    """
    print(f"\nQuestion {question_number}: {question_text}")
    for index, answer in enumerate(shuffled_answers):
        letter = chr(ord("A") + index)
        print(f"  {letter}) {answer}")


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


def run_game(question_bank_file):
    """Runs the Argon Python RPG game loop from start to finish.

    Loads and validates the question bank, then repeatedly selects a
    question matching the player's current tier, displays it, checks
    the player's answer, and updates the player's progress until the
    player wins or exhausts the available questions.


    Args:
        question_bank_file (str): Path to the JSON question bank file.

    Returns:
        None.

    Side Effects:
        Reads from and prints to the terminal; reads the question
        bank file from disk.

    Primary Author:
        Deivy Casso II
    """
    qm = QuestionManager()
    qm.load_questions(question_bank_file)
    qm.question_validator()

    player = Player()
    question_number = 1

    print("=== Argon Game! ===")
    print("Answer each question correctly to damage the boss.")
    print("WARNING: If you answer wrong, you'll get knocked down a tier!\n")

    while not player.is_game_over():
        filtered = qm.filter_questions(player.difficulty)
        question = qm.select_random_question(filtered)

        if question is None:
            print(f"\nYou ran out of questions at the {player.difficulty} tier!")
            print("Out of luck -- you must start again from the beginning.")
            player = Player()
            qm.question_history.clear()
            continue

        shuffled = qm.shuffle_answers(question["ans"], question["wrong"])
        correct_index = qm.find_correct_index(shuffled, question["ans"])

        display_question(question_number, question["question"], shuffled)
        choice_index = get_player_choice(len(shuffled))
        question_number += 1

        player.update_player_progress(choice_index == correct_index)

    print("\n=== Game Over: Victory! ===")


if __name__ == "__main__":
    bank_file = sys.argv[1] if len(sys.argv) > 1 else "question_bank.json-1"
    run_game(bank_file)