import json
import os

class DatasetLoader:
    def __init__(self, path="data/quotes.json"):
        self.path = path

    def load(self):
        """
        Loads the quotes dataset from JSON.
        """
        if not os.path.exists(self.path):
            raise FileNotFoundError(f"Dataset not found at {self.path}.")

        with open(self.path, "r", encoding="utf-8") as f:
            data = json.load(f)

        return data
