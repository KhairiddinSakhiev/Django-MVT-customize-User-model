from django.contrib import admin
from .models import Vacancy, Applications, PhoneCountryCode


admin.site.register(Vacancy)
admin.site.register(Applications)
admin.site.register(PhoneCountryCode)