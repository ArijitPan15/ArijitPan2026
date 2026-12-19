from django.contrib import admin
from .models import AuditEvent, Comment, Ticket

class ReadOnlyAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False
    def has_change_permission(self, request, obj=None):
        return False
    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(Ticket)
class TicketAdmin(ReadOnlyAdmin):
    list_display = ("id", "title", "status", "priority", "reporter", "assignee", "created_at")
    list_filter = ("status", "priority")
    search_fields = ("title", "reporter__username")

@admin.register(Comment)
class CommentAdmin(ReadOnlyAdmin):
    list_display = ("id", "ticket", "author", "created_at")
    search_fields = ("body",)

@admin.register(AuditEvent)
class AuditEventAdmin(ReadOnlyAdmin):
    list_display = ("id", "ticket", "actor", "action", "created_at")
    list_filter = ("action",)
