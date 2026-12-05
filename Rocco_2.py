import json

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
