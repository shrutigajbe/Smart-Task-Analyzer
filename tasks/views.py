from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .scoring import calculate_priority_score

class AnalyzeTasksView(APIView):
    def post(self, request):
        try:
            data = request.data
            
            
            if isinstance(data, list):
                tasks_data = data
            
            elif isinstance(data, dict) and 'tasks' in data:
                tasks_data = data['tasks']
            else:
                
                tasks_data = []

            strategy = request.data.get('strategy', 'smart_balance')
            
            if not tasks_data:
                return Response({'error': 'No tasks provided in the request'}, status=status.HTTP_400_BAD_REQUEST)

            scored_tasks = []
            for task_data in tasks_data:
                
                score = calculate_priority_score(task_data, strategy)
                task_data['score'] = score
                scored_tasks.append(task_data)
            
            
            scored_tasks.sort(key=lambda x: x['score'], reverse=True)
            
            return Response({'tasks': scored_tasks}, status=status.HTTP_200_OK)
        
        except Exception as e:
            print(f"Error in AnalyzeTasksView: {e}")
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class SuggestTasks(APIView):
    def get(self, request):
        return Response({'tasks': []}, status=status.HTTP_200_OK)
