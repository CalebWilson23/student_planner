from django.shortcuts import render, redirect, get_object_or_404
from .models import Assignment
from .forms import AssignmentForm
from django.db.models import Q
from datetime import timedelta
from django.utils import timezone
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
# Create your views here.


# Displays the main assignment dashboard
@login_required
# Displays the main assignment dashboard
def dashboard(request):

    # Retrieves unfinished assignments and sorts them by due date
    assignments = Assignment.objects.filter(
        owner=request.user,
        completed=False
    ).order_by('due_date', 'id')

    # Gets the search text from the URL
    search_query = request.GET.get('search', '').strip()

    # Gets the selected priority filter
    priority_filter = request.GET.get('priority', '')

    # Searches assignments by title OR course
    if search_query:
        assignments = assignments.filter(
            Q(title__icontains=search_query) |
            Q(course__icontains=search_query)
        )

    # Filters assignments by priority
    if priority_filter in ['High', 'Medium', 'Low']:
        assignments = assignments.filter(
            priority=priority_filter
        )

    
    # Get today's date
    today = timezone.localdate()

    # Calculate the date three days from today
    upcoming_date = today + timedelta(days=3)

    # Check the due date of each unfinished assignment
    for assignment in assignments:

        # Assignment is past its due date
        if assignment.due_date < today:
            assignment.due_status = "overdue"

        # Assignment is due today or within three days
        elif assignment.due_date <= upcoming_date:
            assignment.due_status = "due_soon"

        # Assignment has more than three days remaining
        else:
            assignment.due_status = "on_schedule"


        # Counts all assignments belonging to the current user
    total_assignments = Assignment.objects.filter(
        owner=request.user
    ).count()

    # Counts the current user's completed assignments
    completed_count = Assignment.objects.filter(
        owner=request.user,
        completed=True
    ).count()

    # Counts the current user's pending assignments
    pending_count = Assignment.objects.filter(
        owner=request.user,
        completed=False
    ).count()

    # Sends the information to dashboard.html
    context = {
        'assignments': assignments,
        'total_assignments': total_assignments,
        'completed_count': completed_count,
        'pending_count': pending_count,
        'search_query': search_query,
        'priority_filter': priority_filter,
    }

    return render(
        request,
        'assignments/dashboard.html',
        context
    )


# Displays and processes the Add Assignment form
@login_required
def add_assignment(request):

    # Checks if the user submitted the form
    if request.method == 'POST':

        form = AssignmentForm(request.POST)

        # Checks that the information is valid
        if form.is_valid():

            # Creates the assignment without saving it yet
            assignment = form.save(commit=False)

            # Assigns ownership to the logged-in user
            assignment.owner = request.user

            # Saves the assignment to the database
            assignment.save()

            return redirect('dashboard')

    else:
        form = AssignmentForm()

    return render(
        request,
        'assignments/add_assignment.html',
        {'form': form}
    )


# Allows the user to edit their own assignment
@login_required
def edit_assignment(request, assignment_id):

    # Retrieves the assignment only if the user owns it
    assignment = get_object_or_404(
        Assignment,
        id=assignment_id,
        owner=request.user
    )


    # Checks if the user submitted the form
    if request.method == 'POST':

        # Loads the submitted information into the existing assignment
        form = AssignmentForm(request.POST, instance=assignment)

        # Checks that the information is valid
        if form.is_valid():

            # Saves the changes
            form.save()

            # Returns to the dashboard
            return redirect('dashboard')

    else:
        # Displays the existing assignment information in the form
        form = AssignmentForm(instance=assignment)

    return render(
        request,
        'assignments/edit_assignment.html',
        {'form': form}
    )


# Deletes an assignment belonging to the current user
@login_required
def delete_assignment(request, assignment_id):

        # Prevents users from deleting another user's assignment
    assignment = get_object_or_404(
        Assignment,
        id=assignment_id,
        owner=request.user
    )

    # Checks if the user confirmed the deletion
    if request.method == 'POST':

        # Deletes the selected assignment from the database
        assignment.delete()

        # Returns the user to the dashboard
        return redirect('dashboard')

    # Displays the delete confirmation page
    return render(
        request,
        'assignments/delete_assignment.html',
        {'assignment': assignment}
    )


# Marks the user's assignment as completed
@login_required
def mark_completed(request, assignment_id):

    # Retrieves only an assignment owned by the current user
    assignment = get_object_or_404(
        Assignment,
        id=assignment_id,
        owner=request.user
    )

    # Only modifies the assignment through a POST request
    if request.method == 'POST':

        assignment.completed = True

        assignment.save()

    return redirect('dashboard')


# Displays the current user's completed assignments
@login_required
def completed_assignments(request):

    # Retrieves only completed assignments owned by the user
    assignments = Assignment.objects.filter(
        owner=request.user,
        completed=True
    )

    return render(
        request,
        'assignments/completed_assignments.html',
        {'assignments': assignments}
    )


# Allows new users to create an account
def register(request):

    # Checks if the user submitted the registration form
    if request.method == 'POST':

        # Retrieves the submitted registration information
        form = UserCreationForm(request.POST)

        # Checks if the registration information is valid
        if form.is_valid():

            # Creates and saves the new user
            user = form.save()

            # Automatically logs in the new user
            login(request, user)

            # Redirects the user to the dashboard
            return redirect('dashboard')

    else:

        # Creates an empty registration form
        form = UserCreationForm()

    # Displays the registration page
    return render(
        request,
        'assignments/register.html',
        {'form': form}
    )

# Learned Techniques page
def learned_techniques(request):
    return render(request, 'assignments/learned_techniques.html')
