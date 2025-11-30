from datetime import datetime, date, timedelta

def calculate_priority_score(task, strategy="smart_balance"):
    
    today = date.today()
    
    
    due_date_str = task['due_date']
    if isinstance(due_date_str, str):
        due_date = datetime.strptime(due_date_str, '%Y-%m-%d').date()
    else: 
        due_date = due_date_str
    
    days_until_due = (due_date - today).days

    
    if days_until_due < 0:  
        urgency_score = 120 + abs(days_until_due) * 10
    elif days_until_due <= 1:  
        urgency_score = 100 + (1 - days_until_due) * 10
    elif days_until_due <= 3:  
        urgency_score = 80 + (3 - days_until_due) * 5
    elif days_until_due <= 7:  
        urgency_score = 60 + (7 - days_until_due) * 2
    elif days_until_due <= 30:  
        urgency_score = 40 + (30 - days_until_due) * 0.5
    else:  
        urgency_score = 20

    
    if task['estimated_hours'] <= 1:
        effort_score = 100
    elif task['estimated_hours'] <= 3:
        effort_score = 80
    elif task['estimated_hours'] <= 8:
        effort_score = 60
    else:
        effort_score = 30

    
    importance_score = task['importance'] * 10

    
    if strategy == "fastest_wins":
        score = (effort_score * 0.7) + (urgency_score * 0.2) + (importance_score * 0.1)
    elif strategy == "high_impact":
        score = (importance_score * 0.7) + (urgency_score * 0.2) + (effort_score * 0.1)
    elif strategy == "deadline_driven":
        score = (urgency_score * 0.8) + (importance_score * 0.15) + (effort_score * 0.05)
    else:  
        score = (urgency_score * 0.4) + (importance_score * 0.3) + (effort_score * 0.2) + (len(task.get('dependencies', [])) * 0.1)

   
    if days_until_due < 0:
        score += 200

    return score