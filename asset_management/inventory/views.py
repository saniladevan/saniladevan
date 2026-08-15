from django.shortcuts import render
from .models import Asset, InventoryItem, Assignment, RepairTicket


def home(request):

    assets = Asset.objects.all()
    inventory = InventoryItem.objects.all()
    assignments = Assignment.objects.all()
    repairs = RepairTicket.objects.all()

    context = {
        'assets': assets,
        'inventory': inventory,
        'assignments': assignments,
        'repairs': repairs,
    }

    return render(request, 'index.html', context)