from django.contrib import admin
from .models import (
    PersonalInfo, ProfileInfo, AddressInfo,
)

admin.site.register(PersonalInfo)
admin.site.register(ProfileInfo)
admin.site.register(AddressInfo)

