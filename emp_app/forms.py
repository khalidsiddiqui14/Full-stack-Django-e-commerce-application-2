from django import forms
from .models import Employee


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [
            'first_name',
            'last_name',
            'salary',
            'bonus',
            'phone',
            'dept',
            'role',
        ]

    # salary validation
    def clean_salary(self):
        salary = self.cleaned_data.get('salary')
        if salary is None or salary <= 0:
            raise forms.ValidationError("Salary must be greater than 0")
        return salary

    # phone validation
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if not phone.isdigit():
            raise forms.ValidationError("Phone must contain only digits")
        if len(phone) < 10:
            raise forms.ValidationError("Phone number must be at least 10 digits")
        return phone
