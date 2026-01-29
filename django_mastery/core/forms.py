from django import forms
from .models import Skill, LanguangeSpeak

class SkillForm(forms.ModelForm):
  class Meta:
    model=Skill
    fields = ['name', 'level']
    
  
  def clean_level(self):
    level = self.cleaned_data['level']
    if level < 1 or level > 5:
      raise forms.ValidationError('Level must be between 1 and 5')
    return level

class LanguangeSpeakForm(forms.ModelForm):
  class Meta:
    model = LanguangeSpeak
    fields = ["name", "level"]