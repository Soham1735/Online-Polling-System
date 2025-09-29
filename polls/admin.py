from django.contrib import admin
from .models import Poll,Choice,Vote

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 1

@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
    list_display = ('id','question','created_at')
    inlines = (ChoiceInline,)

@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('id','poll','ip_address','created_at')
    readonly_fields = ('created_at',)


# Register your models here.
