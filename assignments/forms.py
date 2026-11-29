# Imports Django's form tools
from django import forms

# Imports our Assignment model
from .models import Assignment


# Creates a form based on the Assignment model
class AssignmentForm(forms.ModelForm):

    class Meta:

        # Connects this form to the Assignment model
        model = Assignment

        # Fields the user can enter
        fields = [
            'title',
            'course',
            'description',
            'due_date',
            'priority',
            'completed',
        ]

        # Makes the due date field use a calendar
        widgets = {
            'due_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }

