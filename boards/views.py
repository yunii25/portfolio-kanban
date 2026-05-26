from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Task

def kanban_board(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        task_id = request.POST.get('task_id')
        
        # 1. GLOBAL SOFT DELETE
        if action == 'delete' and task_id:
            task = get_object_or_404(Task, id=task_id)
            task.is_deleted = True
            task.deleted_at = timezone.now()
            task.save()
            
        # 2. GLOBAL EDIT/UPDATE
        elif action == 'edit' and task_id:
            task = get_object_or_404(Task, id=task_id)
            title = request.POST.get('title')
            description = request.POST.get('description')
            if title:
                task.title = title
                task.description = description
                task.save()
            
        # 3. RECOVERY MECHANISM
        elif action == 'restore' and task_id:
            task = get_object_or_404(Task, id=task_id)
            task.is_deleted = False
            task.deleted_at = None
            task.status = 'todo'
            task.save()
                
        # 4. CREATE
        elif action == 'create':
            title = request.POST.get('title')
            description = request.POST.get('description')
            status = request.POST.get('status', 'todo')
            if title:
                Task.objects.create(title=title, description=description, status=status, order=0)
                
        # 5. DRAG & DROP SORTING
        elif action == 'update_sort':
            target_status = request.POST.get('new_status')
            ordered_id_list = request.POST.get('ordered_ids', '').split(',')
            
            if target_status and ordered_id_list:
                for index, t_id in enumerate(ordered_id_list):
                    if t_id:
                        Task.objects.filter(id=t_id).update(status=target_status, order=index)
                        
        return redirect('kanban_board')

    active_tasks = Task.objects.filter(is_deleted=False).order_by('order', '-created_at')
    trash_tasks = Task.objects.filter(is_deleted=True).order_by('-deleted_at')
    
    context = {
        'todo': [t for t in active_tasks if t.status == 'todo'],
        'inprogress': [t for t in active_tasks if t.status == 'inprogress'],
        'done': [t for t in active_tasks if t.status == 'done'],
        'trash': trash_tasks,
    }
    
    return render(request, 'boards/board.html', context)