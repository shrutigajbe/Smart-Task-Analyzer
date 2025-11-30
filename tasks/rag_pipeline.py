from datetime import datetime
from .embedder import Embedder
from .faiss_index import FaissIndex
from .scoring import calculate_priority

class RAGPipeline:
    def __init__(self, dimension=384):
        self.embedder = Embedder()
        self.index = FaissIndex(dimension=dimension)
        self.text_data = []  

    def add_tasks(self, tasks):
        texts = [task["title"] for task in tasks]
        embeddings = self.embedder.embed(texts)
        self.index.add(embeddings, texts)
        self.text_data.extend(tasks)

    def analyze_tasks(self, tasks, strategy="smart_balance"):
        scored_tasks = []

        for task in tasks:
            try:
                importance = int(task.get("importance", 5))
                effort = int(task.get("estimated_hours", 1))
                due_date_str = task.get("due_date", None)
                dependencies = task.get("dependencies", [])

                if due_date_str:
                    due_date = datetime.strptime(due_date_str, "%Y-%m-%d")
                    days_left = (due_date - datetime.now()).days
                else:
                    days_left = 0

                if strategy == "fastest_wins":
                    score = 10 / effort + importance
                elif strategy == "high_impact":
                    score = importance * 2
                elif strategy == "deadline_driven":
                    score = max(0, 10 - days_left) + importance
                else:  
                    urgency_score = max(0, 10 - days_left)
                    effort_score = 10 / effort
                    dependency_score = len(dependencies) * 2
                    score = urgency_score + importance + effort_score + dependency_score

                task_copy = task.copy()
                task_copy["score"] = round(score, 2)
                task_copy["reason"] = f"Score based on strategy '{strategy}': {task_copy['score']}"
                scored_tasks.append(task_copy)

            except Exception as e:
                continue

        return sorted(scored_tasks, key=lambda x: x["score"], reverse=True)

    def suggest_top_tasks(self, tasks, top_n=3, strategy="smart_balance"):
        analyzed = self.analyze_tasks(tasks, strategy=strategy)
        return analyzed[:top_n]
