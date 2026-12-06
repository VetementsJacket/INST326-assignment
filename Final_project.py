import random
import json

class QuestionManager:

    def __init__(self):
            self.question_bank = []
            self.question_history = set()

    def load_questions(self, file_path):
        """
    Loads external question bank file.
    
    Official Group Description:
        Opens the specified question bank file and parses its contents into python objects so that the game can access and process the stored programming questions.
        
    Personal Notes:
        This code was pretty simple, it just loads the json file of questions, and lists them under self.questions. It also has some error codes, if the provided file cannot be found, or its not a JSON file in the right format.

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
                self.questions = json.load(file)
                return self.questions
        except FileNotFoundError:
            print(f"Error: The file {file_path} could not be found.")
            raise
        except json.JSONDecodeError:
            print(f"Error: File {file_path} cannot be parsed, invalid JSON format.")
            raise

    def question_validator(self):
        """
    Checks question bank for missing or invalid information.
    
    Explanation by Group:
        
    Iterates through every question entry to ensure that all required keys and information are present. If invalid info is encountered, raises a descriptive exception explaining the problem so that invalid data does not cause errors during gameplay.
    
    Personal Notes (Rocco Lilli):
    
    Essentially, it takes the list that the JSON file was converted to in the last function I made, and pushes it through this system. I broke the questions down into obvious typical categories, ID to identify which question we were on, difficulty, category, question, answer. If any of those are formatted incorrectly, the question bank won't be accepted, and it will point the user to the exact index that their bank failed at.
        
    There is definetly multiple ways to do this, but I always think that listing everything out piece by piece is easiest for me to comprehend. Although I know that it is a headache for some that prefer more efficient ways of doing things, haha.
    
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
            raise ValueError("Questions must be in list format. They should have been converted to a list before being passed to this function. Please check question bank.")
    
        if len(questions) == 0:
            raise ValueError("Looks like the question bank is empty! Add some questions!")
    
        needed_keys = {"id", "question", "diff", "category", "ans"}
        difficulties = {"easy", "medium", "hard"}
    
        for index, entry in enumerate(questions):
            if not isinstance(entry, dict):
                raise ValueError(f"Each question must be in the form of a dictionary. Error found at index {index}")
            missing_keys = needed_keys - entry.keys()
            if missing_keys:
                raise KeyError(f"Missing keys: {missing_keys}. Error found at index {index}. Please include the following keys: {needed_keys}.")
            if not isinstance(entry["id"], int):
                raise ValueError(f"Question ID must be an integer. Error found at index {index}. Please make sure that the question is represented by a whole number for it's ID.")
            if not isinstance(entry["question"], str):
                raise ValueError(f"Question text must be a string. Error found at index {index}. Make sure all questions make sense!")
            if entry["diff"] not in difficulties:
                raise ValueError(f"Difficulty must be {difficulties}. Error found at index {index}. No insane mode on this game!")
            if not isinstance(entry["category"], str):
                raise ValueError(f"Category must be formatted as a string. Error found at index {index}. I've never seen that category before... are you sure?")
            if not isinstance(entry["ans"], str):
                raise ValueError(f"Answer must be formatted as a string. Error found at index {index}. How will we defeat the boss with no answers!")
        
            return True

    def filter_questions(self, difficulty):
        filter_questions = []

        for question in self.question_bank:
            if self.question_bank["diff"] == difficulty:
                return filter_questions.append(question)

    def select_random_question(self, filtered_questions):

        unused_questions = [q for q in filtered_questions if q["id"] not in 
                     filtered_questions]
        if not unused_questions:
            return None

        chosen = random.choice(unused_questions)
        self.question_history.add(chosen["id"])
        return chosen

    def shuffle_answers(correct_answer, incorrect_answers):
        """
    Randomizes the display order of multiple-choice answers.

    It combines the correct answer with all other incorrect answer choices
    into a single list. Then it utilizes a randomization process to shuffle
    the positions of the answers so that players can't memorize
    the correct answer's letter or position.

    Args:
        correct_answer (str): The correct answer to the question.
        incorrect_answers (list): A collection of incorrect answers.

    Returns:
        list: A shuffled list that which contains the correct answer and
        all incorrect answer choices.

    Primary Author:
        Deivy Casso II
    """

        if not isinstance(correct_answer, str) or correct_answer == "":
            raise ValueError("Correct answer have to be a non-empty string.")

        if not isinstance(incorrect_answers, list) or len(incorrect_answers
                                                          ) == 0:
            raise ValueError("Incorrect answers have to be a non-empty list.")

        answers = [correct_answer]

        for answer in incorrect_answers:
            if not isinstance(answer, str) or answer == "":
                raise ValueError("All answers are only non-empty strings.")

            if answer in answers:
                raise ValueError("No Duplicate answers.")

            answers.append(answer)

        random.shuffle(answers)

        return answers
        


    