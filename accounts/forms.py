from django import forms

class DiseaseDetectionForm(forms.Form):
    image = forms.ImageField(label="Upload Chicken Photo")
