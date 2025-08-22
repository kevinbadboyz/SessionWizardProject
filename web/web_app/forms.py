from django import forms
from django.db.models import Q
from django.forms import ModelForm, inlineformset_factory
from django.contrib.auth.forms import UserCreationForm
from .models import (
    PersonalInfo, ProfileInfo, AddressInfo,
)
from django.conf import settings
from django.core.files.base import ContentFile
from PIL import Image as PILImage
import io

class PersonalInfoForm(ModelForm):
    class Meta:
        model = PersonalInfo
        fields = '__all__'

class ProfileInfoForm(ModelForm):
    class Meta:
        model = ProfileInfo
        fields = '__all__'

class AddressInfoForm(ModelForm):
    class Meta:
        model = AddressInfo
        fields = '__all__'

class PersonalInfoAndProfileInfoForm(forms.Form):
    name = forms.CharField(label = 'Nama', required = True, 
        widget = forms.TextInput(
            attrs = {'class':'form-control',}            
            )
        )
    email = forms.EmailField(label = 'Email', required = True,  
        widget = forms.EmailInput(
            attrs = {'class':'form-control',}            
            )
        )
    avatar = forms.ImageField(label = 'Photo', required = True, 
        widget = forms.ClearableFileInput(
            attrs = {'class':'form-control',}            
            )
        )
    bio = forms.CharField(label = 'Biografi', required = True,  
        widget = forms.Textarea(
            attrs = {'class':'form-control', 'rows' : 3}            
            )
        )
    
    def clean_avatar(self):
        avatar_raw = self.cleaned_data.get('avatar')
        if avatar_raw:
            try:
                # Open the image with Pillow
                img = PILImage.open(avatar_raw)
                # Get image format (e.q 'jpeg', 'jpg', 'png')
                img_format = img.format

                # Define allowed image formats in your settings.py
                if img_format not in settings.VALID_IMAGE_FORMATS:
                    raise forms.ValidationError(f'Unsupported image format : {img_format}')
                
                # Reset file pointer after reading with Pillow
                avatar_raw.seek(0)
            except PILImage.UnidentifiedImageError:
                raise forms.ValidationError('Uploaded file is not a valid image...')
        return avatar_raw

class PersonalInfoFormII(forms.Form):
    name = forms.CharField(label = 'Nama', required = True, 
        widget = forms.TextInput(
            attrs = {'class':'form-control',}            
            )
        )
    email = forms.EmailField(label = 'Email', required = True,  
        widget = forms.EmailInput(
            attrs = {'class':'form-control',}            
            )
        )
    
class ProfileInfoFormII(forms.Form):
    avatar = forms.ImageField(label = 'Photo', required = True, 
        widget = forms.ClearableFileInput(
            attrs = {'class':'form-control',}            
            )
        )
    bio = forms.CharField(label = 'Biografi', required = True,  
        widget = forms.Textarea(
            attrs = {'class':'form-control', 'rows' : 3}            
            )
        )
    
class AddressInfoFormII(forms.Form):
    name_add = forms.CharField(label = 'Alamat', required = True, 
        widget = forms.TextInput(
            attrs = {'class':'form-control',}            
            )
        )
    city_add = forms.CharField(label = 'Kota', required = True,  
        widget = forms.TextInput(
            attrs = {'class':'form-control',}            
            )
        )
