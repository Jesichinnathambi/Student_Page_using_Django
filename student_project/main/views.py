from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def student_list(request):
    students = Student.objects.all()

    search_query = request.GET.get('search')
    dept_filter = request.GET.get('department')

    if search_query:
        students = students.filter(name__icontains=search_query)

    if dept_filter and dept_filter != "All":
        students = students.filter(department=dept_filter)

    departments = Student.objects.values_list('department', flat=True).distinct()

    context = {
        'students': students,
        'departments': departments,
    }
    return render(request, 'student_list.html', context)

def student_create(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            department=request.POST['department'],
            age=request.POST['age']
        )
        return redirect('/')
    return render(request, 'student_form.html')

def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.department = request.POST['department']
        student.age = request.POST['age']
        student.save()
        return redirect('/')
    return render(request, 'student_form.html', {'student': student})

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('/')
