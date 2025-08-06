from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Userprofile, Stock, Feedstock, Farmer, Request

class CustomUserAdmin(UserAdmin):
    model = Userprofile
    list_display = ('username', 'email', 'phone', 'title', 'is_salesagent', 'is_manager')
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('phone', 'title', 'is_salesagent', 'is_manager')}),
    )

admin.site.register(Userprofile, CustomUserAdmin)
admin.site.register(Stock)
admin.site.register(Feedstock)
admin.site.register(Farmer)
admin.site.register(Request)
