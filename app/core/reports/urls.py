from django.urls import path
from .views.sale_report.views import SaleReportView
from .views.purchase_report.views import PurchaseReportView
from .views.historialmedical_report.views import HistorialMedicalReportView

urlpatterns = [
    path('sale/', SaleReportView.as_view(), name='sale_report'),
    path('purchase/', PurchaseReportView.as_view(), name='purchase_report'),
    path('historial/medical/', HistorialMedicalReportView.as_view(), name='historial_medical_report'),
]
