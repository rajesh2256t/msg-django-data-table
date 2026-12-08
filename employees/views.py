from django.shortcuts import render
from .models import Employee
from django.db.models import Q
from django.core.paginator import Paginator
def employee_list(request):
    employees = Employee.objects.all()
    search_query = request.GET.get('search', '')
    department = request.GET.get('department', '')
    print("Selected Department:", department)
    sort_by = request.GET.get('sort', '')
    if search_query:
        employees = Employee.objects.filter(
            Q(name__icontains=search_query) | Q(email__icontains=search_query) | Q(role__icontains=search_query) | Q(department__icontains=search_query)
        )
    if department:
        employees = employees.filter(department=department)
    allowed_sort_fields = [
        'name',
        '-name',
        'salary',
        '-salary',
        'joined_on',
        '-joined_on'
   ]
    if sort_by in allowed_sort_fields:
        employees = employees.order_by(sort_by)
    else:
        employees = employees.order_by('id')
    per_page = request.GET.get('per_page', '10')
    per_page = int(per_page) if per_page in ['10', '25', '50'] else 10
    paginator = Paginator(employees, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    start_index = page_obj.start_index() if page_obj else 0
    end_index = page_obj.end_index() if page_obj else 0
    total_count = paginator.count
    return render(request, 'employees/list.html', {
        'employees': page_obj,
        'search_query': search_query,
        'department': department,
        'sort_by': sort_by,
        'per_page': per_page,       
        'start_index': start_index,
        'end_index': end_index,
        'total_count': total_count,
    })
