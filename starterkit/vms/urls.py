from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from _keenthemes.views import SystemView
from .import views

app_name = 'vms'

urlpatterns = [
    path('home/', views.VMSHomeView.as_view(template_name = 'vms/vms-home.html'), name='vms-home'),

    # Business Visitor urls
    path('business-visitor/', views.BusinessVisitorHomeView.as_view(template_name = 'vms/businessvisitor/home.html'), name='business-visitor'),
    path('business-visitor-checkin/', views.BusinessVisitorCheckinHomeView.as_view(template_name = 'vms/businessvisitor/home.html'), name='business-visitor-checkin'),
    path('add-business-visitor/', views.AddBusinessVisitor.as_view(template_name = 'vms/businessvisitor/add-visitor.html'), name='add-business-visitor'),
    path('update-business-visitor/<int:pk>/', views.UpdateBusinessVisitor.as_view(template_name = 'vms/businessvisitor/update-visitor.html'), name='update-business-visitor'),
    path('businessvisitor/duplicate/<int:pk>/', views.DuplicateBusinessVisitorView.as_view(template_name = 'vms/businessvisitor/duplicate-visitor.html'), name='duplicate-business-visitor'),
    path('businessvisitor/delete/<int:pk>/', views.DeleteBusinessVisitorView.as_view(), name='delete-business-visitor'),
    path('businessvisitor/view/<int:pk>/', views.DetailsBusinessVisitorView.as_view(template_name = 'vms/businessvisitor/view-visitor.html'), name='view-business-visitor'),

    # Patient Room urls
    path('patient-home/', views.PatientRoomListView.as_view(template_name = 'vms/patientroom/patient-home.html'), name='patient-home'),
    path('add-patient-room/', views.AddPatientRoom.as_view(template_name = 'vms/patientroom/add-patientroom.html'), name='add-patient-room'),
    path('upload-patient-room/', views.PatientDataUploadView.as_view(template_name = 'vms/patientroom/upload-patientroom.html'), name='upload-patient-room'),
    path('update-patient-room/<int:pk>/', views.UpdatePatientRoom.as_view(template_name = 'vms/patientroom/update-patientroom.html'), name='update-patient-room'),
    path('patientroom/view/<int:pk>/', views.PatientRoomView.as_view(template_name = 'vms/patientroom/view-patientroom.html'), name='view-patient-room'),

    # Patient Visitor urls
    path('patient-visitor/', views.PatientVisitorHomeView.as_view(template_name = 'vms/patientvisitor/home.html'), name='patient-visitor'),
    path('patient-checkin-visitor/', views.PatientVisitorCheckinView.as_view(template_name = 'vms/patientvisitor/home.html'), name='patient-checkin-visitor'),
    path('add-patient-visitor/', views.AddPatientVisitor.as_view(template_name = 'vms/patientvisitor/add-patientvisitor.html'), name='add-patient-visitor'),
    path('update-patient-visitor/<int:pk>/', views.UpdatePatientVisitor.as_view(template_name = 'vms/patientvisitor/update-patientvisitor.html'), name='update-patient-visitor'),
    path('patientvisitor/duplicate/<int:pk>/', views.DuplicatePatientVisitorView.as_view(template_name = 'vms/patientvisitor/duplicate-patientvisitor.html'), name='duplicate-patient-visitor'),
    path('patientvisitor/delete/<int:pk>/', views.DeletePatientVisitorView.as_view(), name='delete-patient-visitor'),
    path('patientvisitor/view/<int:pk>/', views.DetailsPatientVisitorView.as_view(template_name = 'vms/patientvisitor/view-patientvisitor.html'), name='view-patient-visitor'),

    # Caretaker urls
    path('caretaker/', views.CareTakerHomeView.as_view(template_name = 'vms/caretaker/home-caretaker.html'), name='caretaker'),
    path('add-caretaker/', views.AddCareTaker.as_view(template_name = 'vms/caretaker/add-caretaker.html'), name='add-caretaker'),
    path('update-caretaker/<int:pk>/', views.UpdateCareTaker.as_view(template_name = 'vms/caretaker/update-caretaker.html'), name='update-caretaker'),
    path('caretaker/view/<int:pk>/', views.DetailsCareTakerView.as_view(template_name = 'vms/caretaker/view-caretaker.html'), name='view-caretaker'),
    path('caretaker/duplicate/<int:pk>/', views.DuplicateCareTakerView.as_view(template_name = 'vms/caretaker/duplicate-caretaker.html'), name='duplicate-caretaker'),
    path('caretaker/delete/<int:pk>/', views.DeleteCareTakerView.as_view(), name='delete-caretaker'),

]