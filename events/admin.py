from django.contrib import admin
from .models import Category, Event, Attendee

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'price',
        'category',
        'organizer',
        'max_capacity',
        'is_active'
    )
    list_filter = ('category', 'is_active')
    search_fields = ('title',)

@admin.register(Attendee)
class AttendeeAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'event',
        'registered_at'
    )
 