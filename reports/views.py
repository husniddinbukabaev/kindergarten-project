from django.shortcuts import render
from serving.models import ServingLog as Serving
from django.db.models import Count


def reports_home(request):
    return render(request, 'reports/serving_reports.html')

def serving_reports(request):
    servings = Serving.objects.all().order_by('-served_at')  

    total_quantity = servings.count()  
    total_days = servings.values('served_at__date').distinct().count()

    return render(request, 'reports/serving_reports.html', {
        'servings': servings,
        'total_quantity': total_quantity,
        'total_days': total_days
    })




