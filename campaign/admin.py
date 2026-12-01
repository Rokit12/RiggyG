from django.contrib import admin

from .models import Milestone, Pledge, RoadStep


@admin.register(Pledge)
class PledgeAdmin(admin.ModelAdmin):
    list_display = ("title", "icon", "order", "published")
    list_editable = ("order", "published")


@admin.register(Milestone)
class MilestoneAdmin(admin.ModelAdmin):
    list_display = ("when", "text", "highlight", "order")
    list_editable = ("highlight", "order")


@admin.register(RoadStep)
class RoadStepAdmin(admin.ModelAdmin):
    list_display = ("when", "text", "current", "order")
    list_editable = ("current", "order")


admin.site.site_header = "Riggy G 2027 supporters: site admin"
admin.site.site_title = "Riggy G 2027 admin"
