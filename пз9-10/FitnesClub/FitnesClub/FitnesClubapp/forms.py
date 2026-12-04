from django import forms
from django.utils import timezone

from .models import Client, Status


class ClientFilterForm(forms.Form):
    q = forms.CharField(
        label='Поиск по ФИО', required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    status = forms.ModelChoiceField(
        label='Статус', required=False,
        queryset=Status.objects.all(), empty_label='— все —',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    date_from = forms.DateField(
        label='С', required=False,
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
    )
    date_to = forms.DateField(
        label='По', required=False,
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
    )
    is_active = forms.BooleanField(
        label='Только активные', required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
    )


class ClientModelForm(forms.ModelForm):

    class Meta:
        model = Client
        fields = ['full_name', 'phone', 'email', 'birth_date']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'birth_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

    def clean_birth_date(self):
        birth = self.cleaned_data['birth_date']
        if birth > timezone.now().date():
            raise forms.ValidationError('Дата рождения не может быть в будущем.')
        return birth

    def clean(self):
        cleaned = super().clean()
        full_name = cleaned.get('full_name', '')
        if len(full_name.split()) < 2:
            raise forms.ValidationError('Укажите минимум фамилию и имя.')
        return cleaned