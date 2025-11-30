# tasks/tests.py
from django.test import TestCase
from datetime import date, timedelta
from .models import Task
from .scoring import calculate_priority_score, detect_circular_dependencies

class TaskScoringTestCase(TestCase):

    def setUp(self):
        self.today = date.today()
        self.tomorrow = self.today + timedelta(days=1)
        self.next_week = self.today + timedelta(days=7)
        self.yesterday = self.today - timedelta(days=1)

    def test_overdue_task_has_high_score(self):
        task = Task(
            title="Overdue Task",
            due_date=self.yesterday,
            estimated_hours=3,
            importance=5,
            dependencies=[]
        )
        score = calculate_priority_score(task)
        self.assertGreater(score, 100)

    def test_low_effort_high_importance(self):
        task = Task(
            title="Quick Important Task",
            due_date=self.next_week,
            estimated_hours=1,
            importance=9,
            dependencies=[]
        )
        score = calculate_priority_score(task)
        self.assertGreater(score, 70)

    def test_scoring_strategies_are_different(self):
        task = Task(
            title="Test Task",
            due_date=self.next_week,
            estimated_hours=5,
            importance=7,
            dependencies=[]
        )
        
        fast_score = calculate_priority_score(task, "fastest_wins")
        impact_score = calculate_priority_score(task, "high_impact")
        deadline_score = calculate_priority_score(task, "deadline_driven")
        
        self.assertNotEqual(fast_score, impact_score)
        self.assertNotEqual(impact_score, deadline_score)

class CircularDependencyTestCase(TestCase):

    def test_detects_simple_cycle(self):
        tasks = [
            {'title': 'A', 'dependencies': ['B']},
            {'title': 'B', 'dependencies': ['C']},
            {'title': 'C', 'dependencies': ['A']}
        ]
        circular = detect_circular_dependencies(tasks)
        self.assertCountEqual(circular, ['A', 'B', 'C'])

    def test_no_cycle(self):
        tasks = [
            {'title': 'A', 'dependencies': ['B']},
            {'title': 'B', 'dependencies': []},
        ]
        circular = detect_circular_dependencies(tasks)
        self.assertEqual(len(circular), 0)