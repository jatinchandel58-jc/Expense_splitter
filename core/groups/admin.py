from django.contrib import admin
from .models import Group, GroupMember

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display= ["id", "name", "created_by"]

@admin.register(GroupMember)
class GroupMemberAdmin(admin.ModelAdmin):
    list_display= ["id", "group", "user"]