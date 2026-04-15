from django.shortcuts import render, get_object_or_404, redirect
from .models import InventoryItem
from .forms import InventoryItemForm
from inventory.models import InventoryItem




def inventory_list(request):
    items = InventoryItem.objects.all()

    total_value = 0
    for item in items:
        item.total_price = item.quantity * item.unit_price
        total_value += item.total_price  

    return render(request, 'inventory_list.html', {
        'items': items,
        'total_value': total_value
    })



def add_item_view(request):
    inventory_items = InventoryItem.objects.all()
    
    if request.method == 'POST':
        name = request.POST.get('name')
        quantity = request.POST.get('quantity')
        unit_price = request.POST.get('unit_price')
        

    return render(request, 'add_item.html', {'inventory_items': inventory_items})
    


def edit_item(request, item_id):
    item = get_object_or_404(InventoryItem, id=item_id)
    if request.method == 'POST':
        form = InventoryItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('inventory:inventory_list')
    else:
        form = InventoryItemForm(instance=item)
    return render(request, 'edit_item.html', {'form': form, 'item': item})

def delete_item(request, item_id):
    item = get_object_or_404(InventoryItem, id=item_id)
    item.delete()
    return redirect('inventory:inventory_list')


def add_item(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        quantity = float(request.POST.get('quantity'))
        unit_price = float(request.POST.get('unit_price'))

        try:
            item = InventoryItem.objects.get(name__iexact=name)
            item.quantity += quantity
            item.unit_price = unit_price  
            item.save()
        except InventoryItem.DoesNotExist:
            InventoryItem.objects.create(name=name, quantity=quantity, unit_price=unit_price)

        return redirect('inventory:inventory_list')
    
    return render(request, 'add_item.html')









