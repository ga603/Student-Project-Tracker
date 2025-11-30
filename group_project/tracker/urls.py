from django.urls import path
from .views import (
    ProjectListView, 
    ProjectCreateView, 
    ProjectUpdateView, 
    ProjectDeleteView, 
    SignUpView
)

urlpatterns = [
    # 1. List Projects (Home)
    path('', ProjectListView.as_view(), name='project_list'),
    
    # 2. Create Project
    path('project/new/', ProjectCreateView.as_view(), name='project_create'),
    
    # 3. Edit Project (The <int:pk> allows it to find the specific project ID)
    path('project/<int:pk>/edit/', ProjectUpdateView.as_view(), name='project_update'),
    
    
    # 4. Delete Project
    path('project/<int:pk>/delete/', ProjectDeleteView.as_view(), name='project_delete'),
    
    # 5. Register
    path('register/', SignUpView.as_view(), name='register'),
]