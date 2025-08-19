from django import forms
from django.core.exceptions import ValidationError

from contact.models import Contact


class ContactForm(forms.ModelForm):
    picture = forms.ImageField(
        widget=forms.FileInput(
            attrs={
                'accept': 'image/*'
            }
        ),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['last_name'].widget.attrs.update({
            'placeholder': 'Aqui a vaca tem teta'
        })

    class Meta:
        model = Contact
        fields = 'first_name', 'last_name', 'phone', 'email', 'description', 'category', 'picture'
        widgets = {
            'first_name': forms.TextInput(
                attrs={
                    'placeholder': 'TETA DA VACA',
                }
            )
        }

    def clean(self):
        cleaned_data = self.cleaned_data
        primeiro_nome = cleaned_data.get('first_name')
        sobrenome = cleaned_data['last_name']
        if primeiro_nome == sobrenome:
            self.add_error('first_name', ValidationError('O nome não pode ser igual ao sobrenome', code='invalid'))
            self.add_error('last_name', ValidationError('O sobrenome não pode ser igual ao nome', code='invalid'))
        # self.add_error(None, ValidationError('Erro Sem campo', code='invalid'))
        # self.add_error(None, ValidationError('Erro Sem campo', code='invalid'))
        return super().clean()

    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')
        if first_name == 'ABC':
            raise ValidationError('NÃO DIGITE ABC NESTE CAMPO, SEU ANIMAL')
        return first_name
