from django.http import HttpResponse
from django.shortcuts import render
from .models import (
    PersonalInfo, ProfileInfo, AddressInfo,
)
from .forms import (
    PersonalInfoForm, ProfileInfoForm, AddressInfoForm,
    PersonalInfoFormII, ProfileInfoFormII, AddressInfoFormII,
    PersonalInfoAndProfileInfoForm,
)
from formtools.wizard.views import SessionWizardView
from django.core.files.storage import FileSystemStorage
from django.conf import settings
import os
from django.db import transaction

class PersonalMultiForm(SessionWizardView):
    template_name = 'index/personal-form.html'
    form_list = [PersonalInfoForm, ProfileInfoForm, AddressInfoForm]
    # form_list = [PersonalInfoFormII, ProfileInfoFormII, AddressInfoFormII]
    file_storage = FileSystemStorage(
        location = os.path.join(settings.MEDIA_ROOT, 'temp_uploads')
    )

    # Method 1 below is successfully function with ModelForm
    # def done(self, form_list, **kwargs):        
    #     for form in form_list:
    #         form.save()
    #     return HttpResponse('Form Submitted....')

    # Method 2 below is successfully function with ModelForm
    # def done(self, form_list, **kwargs):
    #     data = self.get_all_cleaned_data()
    #     personal_form = form_list[0]
    #     personal_form.save()

    #     profile_form = form_list[-1]
    #     profile_form.save()

    #     address_form = form_list[-2]
    #     address_form.save()
       
    #     return HttpResponse('Form Submitted....')

    # Method 3 below is successfully function with ModelForm
    def done(self, form_list, **kwargs):
        data = self.get_all_cleaned_data()
        personal_form = form_list[0]
        profile_form = form_list[-1]
        address_form = form_list[-2]        

        personal = personal_form.save(commit = False)
        personal.name = personal_form.cleaned_data.get('name')
        personal.email = personal_form.cleaned_data.get('email')
        personal.save()

        profile = profile_form.save(commit = False)
        profile.avatar = profile_form.cleaned_data.get('avatar')
        profile.bio = profile_form.cleaned_data.get('bio')
        profile.save()

        address = address_form.save(commit = False)
        address.name = address_form.cleaned_data.get('name')
        address.city = address_form.cleaned_data.get('city')
        address.save()
    
        return HttpResponse('Form Submitted....')
    
    # def process_step(self, form):
    #     data = self.get_all_cleaned_data()
    #     return super().process_step(form)

    # # Method 4 below is successfully function with forms.Form
    # def done(self, form_list, **kwargs):
    #     # data = self.get_all_cleaned_data()
    #     personal_form = form_list[0]
    #     profile_form = form_list[-1]
    #     address_form = form_list[-2]        
        
    #     personal = PersonalInfo()
    #     personal.name = personal_form.cleaned_data.get('name')
    #     personal.email = personal_form.cleaned_data.get('email')
    #     personal.save()
                
    #     profile = ProfileInfo()
    #     profile.avatar = profile_form.cleaned_data.get('avatar')
    #     profile.bio = profile_form.cleaned_data.get('bio')
    #     profile.save()
                
    #     address = AddressInfo()
    #     address.name_add = address_form.cleaned_data.get('name_add')
    #     address.city_add = address_form.cleaned_data.get('city_add')        
    #     address.save()
            
    #     return HttpResponse('Form Submitted....')

class PersonalMultiFormII(SessionWizardView):
    template_name = 'index/personal-form-v2.html'
    form_list = [PersonalInfoAndProfileInfoForm, AddressInfoForm]    
    file_storage = FileSystemStorage(
        location = os.path.join(settings.MEDIA_ROOT, 'temp_uploads')
    )

    def done(self, form_list, **kwargs):
        with transaction.atomic():
            personal_and_profile_form = form_list[0]
            address_form = form_list[-1]        

            name_raw = personal_and_profile_form.cleaned_data['name']
            email = personal_and_profile_form.cleaned_data['email']
            PersonalInfo.objects.create(
                name = name_raw,
                email = email
            )

            avatar_raw = personal_and_profile_form.cleaned_data['avatar']
            bio_raw = personal_and_profile_form.cleaned_data['bio']
            ProfileInfo.objects.create(
                avatar = avatar_raw,
                bio = bio_raw
            )

            address = address_form.save(commit = False)
            address.name = address_form.cleaned_data.get('name')
            address.city = address_form.cleaned_data.get('city')
            address.save()

        # personal = personal_form.save(commit = False)
        # personal.name = personal_form.cleaned_data.get('name')
        # personal.email = personal_form.cleaned_data.get('email')
        # personal.save()

        # profile = profile_form.save(commit = False)
        # profile.avatar = profile_form.cleaned_data.get('avatar')
        # profile.bio = profile_form.cleaned_data.get('bio')
        # profile.save()

        # address = address_form.save(commit = False)
        # address.name = address_form.cleaned_data.get('name')
        # address.city = address_form.cleaned_data.get('city')
        # address.save()
    
        return HttpResponse('Form Submitted....')
