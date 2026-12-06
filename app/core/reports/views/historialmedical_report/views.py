import json

from django.http import HttpResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import TemplateView

from core.clinic.models import Sale
from core.reports.forms import ReportForm
from core.security.mixins import ModuleMixin


class HistorialMedicalReportView(ModuleMixin, TemplateView):
    template_name = 'historialmedical_report/report.html'

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        action = request.POST.get('action', None)
        data = {}
        try:
            if action == 'search_report':
                data = []
                start_date = request.POST['start_date']
                end_date = request.POST['end_date']
                type = request.POST['type']
                search = Sale.objects.filter().exclude(type='venta').order_by('date_joined')
                if len(start_date) and len(end_date):
                    search = search.filter(date_joined__range=[start_date, end_date])
                if len(type):
                    search = search.filter(type=type)
                for m in search:
                    data.append(m.toJSON())
            else:
                data['error'] = 'No ha ingresado una opción'
        except Exception as e:
            data['error'] = str(e)
        return HttpResponse(json.dumps(data), content_type='application/json')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = ReportForm()
        context['title'] = 'Reporte de Historiales Médicos'
        return context
