import json
from django.shortcuts import render
from django.shortcuts import redirect
from django.views.generic import TemplateView
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.csrf import ensure_csrf_cookie
from django.utils.decorators import method_decorator
from django.utils import timezone
from datetime import timedelta
from django.http import JsonResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from . import models

from authentication import models as authmodel


def validate_priority(priority):
    """Return an error message if the priority is invalid, otherwise None."""
    if priority not in models.TaskModel.Priority.values:
        return "Priority must be low, medium or high."
    return None


def get_default_user():
    user, _ = authmodel.User.objects.get_or_create(username="default")
    return user

MAX_TITLE_LENGTH = models.TaskModel._meta.get_field("title").max_length


def error_response(message, status):
    return JsonResponse({"status": "error", "message": message}, status=status)


def parse_json_body(request):
    """Return the decoded JSON object, or None if the body is not a valid JSON object."""
    try:
        data = json.loads(request.body)
    except (ValueError, UnicodeDecodeError):
        return None
    return data if isinstance(data, dict) else None


def validate_title(title):
    """Return an error message if the title is invalid, otherwise None."""
    if not isinstance(title, str) or not title.strip():
        return "Title must not be empty."
    if len(title.strip()) > MAX_TITLE_LENGTH:
        return f"Title must not be longer than {MAX_TITLE_LENGTH} characters."
    return None


def get_user_task(task_id):
    """Return the default user's task with this id, or None if it does not exist."""
    try:
        return models.TaskModel.objects.get(id=task_id, user=get_default_user())
    except (models.TaskModel.DoesNotExist, TypeError, ValueError):
        return None

class SplashView(TemplateView):
    template_name = "splash.html"
    @csrf_exempt
    def post(self,request):
        user = request.user

        if not user.is_authenticated:
            return JsonResponse({"recent_login": False})

        last_login = user.last_login
        if last_login and last_login >= timezone.now() - timedelta(days=14):
            return JsonResponse({"recent_login": True})

        return JsonResponse({"recent_login": False})
    
class DevelopersView(TemplateView):
    template_name = "developers.html"
@method_decorator(ensure_csrf_cookie, name='dispatch')    
# class TaskListCRUDView(LoginRequiredMixin,View):
class TaskListCRUDView(View):
    # login_url = "/auth/login/"
    
    def get(self,request):
        user = get_default_user()
        tasks=models.TaskModel.objects.filter(user=user,is_done=False)
        return render(request,"index.html",{"user":user,"tasks":tasks})
        
    
    def post(self,request):
        data = parse_json_body(request)
        if data is None:
            return error_response("Invalid JSON body.", 400)
        title = data.get('title')
        error = validate_title(title)
        if error:
            return error_response(error, 400)
        description=data.get("description")
        priority=data.get("priority", models.TaskModel.Priority.MEDIUM)
        error = validate_priority(priority)
        if error:
            return error_response(error, 400)
        models.TaskModel.objects.create(
            title=title.strip(),
            discription=description,
            priority=priority,
            user = get_default_user()
        )
        return JsonResponse({
                    'status': 'success',
                }, status=200)

    def put(self, request):
        data = parse_json_body(request)
        if data is None:
            return error_response("Invalid JSON body.", 400)
        task = get_user_task(data.get("id"))
        if task is None:
            return error_response("Task not found.", 404)
        if not data.get("toggle_done"):
            title = data.get("title")
            error = validate_title(title)
            if error:
                return error_response(error, 400)
            priority = data.get("priority", task.priority)
            error = validate_priority(priority)
            if error:
                return error_response(error, 400)
            task.priority = priority
            task.title = title.strip()
            task.discription = data.get("description", "")
        else:
            task.is_done = not task.is_done
        task.save()
        return JsonResponse({"status": "success"})
        
        
        
    def delete(self,request):
        data = parse_json_body(request)
        if data is None:
            return error_response("Invalid JSON body.", 400)
        delete_all = data.get('delete_all', False)
        if delete_all:
            tasks=models.TaskModel.objects.filter(user = get_default_user())
            tasks.delete()
            return JsonResponse({
                    'status': 'success',
                }, status=200)
        id=data.get("id")
        models.TaskModel.objects.filter(user = get_default_user(),id=id).delete()
        return JsonResponse({
                'status': 'success',
            }, status=200)
        
# class CompletedTaskListView(LoginRequiredMixin,View):

class CompletedTaskListView(View):
    def get(self,request):
        user = get_default_user()
        tasks=models.TaskModel.objects.filter(user=user,is_done=True)
        return render(request,"Done.html",{"user":user,"tasks":tasks})
    def put(self,request):
        data = parse_json_body(request)
        if data is None:
            return error_response("Invalid JSON body.", 400)
        task = get_user_task(data.get("id"))
        if task is None:
            return error_response("Task not found.", 404)
        task.is_done = not task.is_done
        task.save()
        return JsonResponse({
                'status': 'success',
            }, status=200)

    
