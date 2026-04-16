from django import forms
from .models import Transaction, Category

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['title', 'amount', 'transaction_type', 'category', 'date', 'note']
        widgets = {
            'title':            forms.TextInput(attrs={'class': 'form-control', 'placeholder': '예: 스타벅스 커피'}),
            'amount':           forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '금액 (원)'}),
            'transaction_type': forms.Select(attrs={'class': 'form-select'}),
            'category':         forms.Select(attrs={'class': 'form-select'}),
            'date':             forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'note':             forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': '메모 (선택)'}),
        }
