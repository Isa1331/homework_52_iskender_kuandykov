from django import forms
from articles.models import Task, STATUS_CHOICES

class TaskForm(forms.ModelForm):
    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'}),
        label="Статус"
    )
    due_date = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'YYYY-mm-dd', 'class': 'form-control'}),
        label="Дата выполнения"
    )

    class Meta:
        model = Task
        fields = ['description', 'status', 'due_date']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
