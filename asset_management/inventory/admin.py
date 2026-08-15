from django.contrib import admin
from .models import Asset, InventoryItem, Assignment, RepairTicket
@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'asset_type',
        'serial_number',
        'status',
        'purchase_date'
    )
    search_fields = (
        'name',
        'asset_type',
        'serial_number'
    )
    list_filter = (
        'status',
        'asset_type',
    )
    ordering = (
        'name',
    )
@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'item_type',
        'quantity',
        'threshold'
    )
    search_fields = (
        'item_type',
    )
    ordering = (
        'item_type',
    )
@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'asset',
        'employee',
        'date_assigned',
        'date_returned'
    )
    search_fields = (
        'asset__name',
        'employee__username'
    )
    list_filter = (
        'date_assigned',
    )
    ordering = (
        '-date_assigned',
    )
@admin.register(RepairTicket)
class RepairTicketAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'asset',
        'issue',
        'status',
        'assigned_technician'
    )
    search_fields = (
        'asset__name',
        'assigned_technician'
    )
    list_filter = (
        'status',
    )
    ordering = (
        'status',
    )
