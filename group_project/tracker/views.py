from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.views import generic
from .models import Project

# 1. READ: List all projects (Home Page)
class ProjectListView(ListView):
    model = Project
    template_name = 'tracker/project_list.html'
    context_object_name = 'projects'

# 2. CREATE: Add a new project (Requires Login)
class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    fields = ['title', 'description', 'status']
    template_name = 'tracker/project_form.html'
    success_url = reverse_lazy('project_list')

    # Assign the logged-in user as the owner of the project
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

# 3. UPDATE: Edit a project (Requires Login + Must be Owner)
class ProjectUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Project
    fields = ['title', 'description', 'status']
    template_name = 'tracker/project_form.html' # We reuse the create form!
    success_url = reverse_lazy('project_list')

    # Security Check: Only the owner can edit
    def test_func(self):
        project = self.get_object()
        return self.request.user == project.user

# 4. DELETE: Remove a project (Requires Login + Must be Owner)
class ProjectDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Project
    template_name = 'tracker/project_confirm_delete.html'
    success_url = reverse_lazy('project_list')

    # Security Check: Only the owner can delete
    def test_func(self):
        project = self.get_object()
        return self.request.user == project.user

# 5. AUTH: Register a new user
class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/register.html'