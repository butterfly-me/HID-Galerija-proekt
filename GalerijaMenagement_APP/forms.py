from django import forms
from GalerijaMenagement_APP.models import *


class IzlozbaForms(forms.ModelForm):
    class Meta:
        model=Izlozbi

        # name = models.CharField(max_length=100, null=True, blank=True)
        # datum = models.DateTimeField(null=True, blank=True)
        # mesto = models.CharField(max_length=100, null=True, blank=True)
        fields=['name','datum','mesto','image']
        widgets={

            'name':forms.TextInput(attrs={'class':'form-control'}),
            'datum': forms.DateTimeInput(attrs={'class': 'form-control'}),
            'mesto': forms.TextInput(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),

        }