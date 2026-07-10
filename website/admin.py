from django.contrib import admin
from .models import Project, About, Skill, ContactMessage, Resume


admin.site.register(Project)

admin.site.register(About)
admin.site.register(Skill)
admin.site.register(ContactMessage)
admin.site.register(Resume)

class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'technology',
        'created_at'
    )

    search_fields = (
        'title',
        'technology'
    )