from typing import Any
import pandas as pd
from django.db.models.query import QuerySet
from _keenthemes.__init__ import KTLayout
from _keenthemes.libs.theme import KTTheme
from django.conf import settings
from django.contrib import messages
from django.db.models.base import Model as Model
from django.db.models.query import QuerySet
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.generic import View, ListView, DetailView, CreateView, DeleteView, FormView
from django.views.generic.edit import UpdateView
from django.urls import reverse, reverse_lazy
from .models import BusinessVisitor, PatientRoomDetails, PatientVisitor, PatientCaretaker
from .forms import BusinessVisitorForm, PatientRoomForm, PatientVisitorForm, PatientVisitorNewForm, CareTakerForm, PatientDataUploadForm


# Create your views here.
class VMSHomeView(View):
    template_name = 'vms/vms-home.html'
    permission_code = 'vms-home'

    def get(self, request):
        context = {
            'layout': 'layout/_default.html'  # Define the layout template
        }
        return render(request, self.template_name, context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        context['layout'] = 'layout/default.html'  # Define the layout template
        return context

class BusinessVisitorHomeView(ListView):
    model = BusinessVisitor
    template_name = 'vms/businessvisitor/home.html'
    context_object_name = 'visitor_list'
    permission_code = 'business-visitor-home'

    def get_queryset(self):
        return BusinessVisitor.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # A function to init the global layout. It is defined in _keenthemes/__init__.py file
        context = KTLayout.init(context)

        # Include vendors and javascript files for dashboard widgets
        KTTheme.addVendor('datatables')
        KTTheme.addJavascriptFile('js/custom/vms/datatable.js')

        return context

class BusinessVisitorCheckinHomeView(ListView):
    model = BusinessVisitor
    template_name = 'vms/businessvisitor/home.html'
    context_object_name = 'visitor_list'
    permission_code = 'business-visitor-home'

    def get_queryset(self):
        # Filter visitors who have checked in but not checked out
        return BusinessVisitor.objects.filter(visitor_checkout__isnull=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # A function to init the global layout. It is defined in _keenthemes/__init__.py file
        context = KTLayout.init(context)
        # Include vendors and javascript files for dashboard widgets
        KTTheme.addVendor('datatables')
        KTTheme.addJavascriptFile('js/custom/vms/datatable.js')
        return context

class AddBusinessVisitor(CreateView):
    model = BusinessVisitor
    form_class = BusinessVisitorForm
    template_name = 'vms/businessvisitor/add-visitor.html'
    success_url = reverse_lazy('vms:business-visitor')
    permission_code = 'add-business-visitor'

    def form_valid(self, form):
        form.instance.createdby = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # A function to init the global layout. It is defined in _keenthemes/__init__.py file
        context = KTLayout.init(context)

        KTTheme.addJavascriptFile('js/custom/vms/add-businessvisitor.js')

        return context

class UpdateBusinessVisitor(UpdateView):
    model = BusinessVisitor
    form_class = BusinessVisitorForm
    template_name = 'vms/businessvisitor/update-visitor.html'
    success_url = reverse_lazy('vms:business-visitor')
    permission_code = 'update-business-visitor'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(BusinessVisitor, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # A function to init the global layout. It is defined in _keenthemes/__init__.py file
        context = KTLayout.init(context)

        KTTheme.addJavascriptFile('js/custom/vms/update-visitor.js')

        return context

class DuplicateBusinessVisitorView(View):
    template_name = 'vms/businessvisitor/duplicate-visitor.html'
    permission_code = 'duplicate-business-visitor'

    def get(self, request, pk):
        visitor = get_object_or_404(BusinessVisitor, pk=pk)
        form = BusinessVisitorForm(instance=visitor)
        # Clear the fields during form load
        form.initial['visitor_checkin'] = None
        form.initial['visitor_checkout'] = None
        form.initial['issued_card_number'] = None
        form.initial['remarks'] = None
        context = {
            'form': form,
            'visitor': visitor,
            'layout': 'layout/_default.html'  # Define the layout template
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        visitor = get_object_or_404(BusinessVisitor, pk=pk)
        form = BusinessVisitorForm(request.POST, request.FILES)
        if form.is_valid():
            new_visitor = form.save(commit=False)
            new_visitor.pk = None  # This will create a new instance instead of updating the existing one
            new_visitor.save()
            return redirect(reverse_lazy('vms:business-visitor'))
        context = {
            'form': form,
            'visitor': visitor,
            'layout': 'layout/_default.html'  # Define the layout template
        }
        return render(request, self.template_name, context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        context['layout'] = 'layout/_default.html'  # Define the layout template
        KTTheme.addJavascriptFile('js/custom/vms/add-businessvisitor.js')
        return context

class DetailsBusinessVisitorView(DetailView):
    model = BusinessVisitor
    template_name = 'vms/businessvisitor/detail-visitor.html'
    permission_code = 'view-business-visitor'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(BusinessVisitor, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context

class DeleteBusinessVisitorView(DeleteView):
    model = BusinessVisitor
    template_name = 'vms/businessvisitor/delete-businessvisitor.html'
    success_url = reverse_lazy('vms:business-visitor')
    permission_code = 'delete-business-visitor'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(BusinessVisitor, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context

class PatientRoomListView(ListView):
    template_name = 'vms/patientroom/patient-home.html'
    context_object_name = 'room_list'
    permission_code = 'patient-home'

    def get_queryset(self):
        return PatientRoomDetails.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # A function to init the global layout. It is defined in _keenthemes/__init__.py file
        context = KTLayout.init(context)

        # Include vendors and javascript files for dashboard widgets
        KTTheme.addVendor('datatables')
        KTTheme.addJavascriptFile('js/custom/vms/list.js')

        return context

    # Patient Data Upload View
class PatientDataUploadView(FormView):
    template_name = 'upload.html'
    form_class = PatientDataUploadForm
    success_url = reverse_lazy('upload_patient_data')

    def form_valid(self, form):
        file = form.cleaned_data['file']
        df = pd.read_excel(file)

        updated_records = 0
        created_records = 0

        for _, row in df.iterrows():
            room_number = row.get('room_number')
            room_type = row.get('room_type')

            if room_number:
                patient_data = {
                    'patient_MRN': row.get('patient_MRN'),
                    'patient_name': row.get('patient_name'),
                    'patient_age': row.get('patient_age'),
                    'patient_remarks': row.get('patient_remarks'),
                    # Add other patient fields here
                }

                # Update existing room or create a new one
                obj, created = PatientRoomDetails.objects.update_or_create(
                    room_number=room_number,
                    defaults={**patient_data, 'room_type': room_type},
                )

                if created:
                    created_records += 1
                else:
                    updated_records += 1

        messages.success(
            self.request,
            f'Upload successful: {updated_records} records updated, {created_records} records created.'
        )
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # A function to init the global layout. It is defined in _keenthemes/__init__.py file
        context = KTLayout.init(context)

        return context

class AddPatientRoom(CreateView):
    model = PatientRoomDetails
    form_class = PatientRoomForm
    template_name = 'vms/patientroom/add-patientroom.html'
    success_url = reverse_lazy('vms:patient-home')
    permission_code = 'add-patient-room'

    def form_valid(self, form):
        form.instance.createdby = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # A function to init the global layout. It is defined in _keenthemes/__init__.py file
        context = KTLayout.init(context)

        KTTheme.addJavascriptFile('js/custom/vms/add-patientroom.js')

        return context

class UpdatePatientRoom(UpdateView):
    model = PatientRoomDetails
    form_class = PatientRoomForm
    template_name = 'vms/patientroom/update-patientroom.html'
    success_url = reverse_lazy('vms:patient-home')
    permission_code = 'update-patient-room'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(PatientRoomDetails, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # A function to init the global layout. It is defined in _keenthemes/__init__.py file
        context = KTLayout.init(context)

        KTTheme.addJavascriptFile('js/custom/vms/add-patientroom.js')

        return context

class PatientRoomView(DetailView):
    model = PatientRoomDetails
    template_name = 'vms/patientroom/view-patientroom.html'
    permission_code = 'view-patient-room'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(PatientRoomDetails, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context

class DeletePatientRoom(DeleteView):
    model = PatientRoomDetails
    template_name = 'vms/patientroom/delete-patientroom.html'
    success_url = reverse_lazy('vms:patient-home')
    permission_code = 'delete-patient-room'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(PatientRoomDetails, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context

class PatientVisitorHomeView(ListView):
    model = PatientVisitor
    template_name = 'vms/patientvisitor/home.html'
    context_object_name = 'visitor_list'
    permission_code = 'patient-visitor-home'

    def get_queryset(self):
        return PatientVisitor.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        KTTheme.addVendor('datatables')
        KTTheme.addJavascriptFile('js/custom/vms/datatable.js')
        return context

class PatientVisitorCheckinView(ListView):
    model = PatientVisitor
    template_name = 'vms/patientvisitor/home.html'
    context_object_name = 'visitor_list'
    permission_code = 'patient-visitor-home'

    def get_queryset(self):
        return PatientVisitor.objects.filter(visitor_checkout__isnull=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        KTTheme.addVendor('datatables')
        KTTheme.addJavascriptFile('js/custom/vms/datatable.js')
        return context

class AddPatientVisitor(CreateView):
    model = PatientVisitor
    form_class = PatientVisitorNewForm
    template_name = 'vms/patientvisitor/add-patientvisitor.html'
    success_url = reverse_lazy('vms:patient-visitor')
    permission_code = 'add-patient-visitor'

    def form_valid(self, form):
        form.instance.createdby = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        KTTheme.addJavascriptFile('js/custom/vms/add-patientvisitor.js')
        return context

class UpdatePatientVisitor(UpdateView):
    model = PatientVisitor
    form_class = PatientVisitorNewForm
    template_name = 'vms/patientvisitor/update-patientvisitor.html'
    success_url = reverse_lazy('vms:patient-visitor')
    permission_code = 'update-patient-visitor'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(PatientVisitor, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        KTTheme.addJavascriptFile('js/custom/vms/update-visitor.js')
        return context

class DuplicatePatientVisitorView(View):
    template_name = 'vms/patientvisitor/duplicate-patientvisitor.html'
    permission_code = 'duplicate-patient-visitor'

    def get(self, request, pk):
        visitor = get_object_or_404(PatientVisitor, pk=pk)
        form = PatientVisitorForm(instance=visitor)
        # Clear the fields during form load
        form.initial['visitor_checkin'] = None
        form.initial['visitor_checkout'] = None
        form.initial['issued_card_number'] = None
        form.initial['remarks'] = None
        context = {
            'form': form,
            'visitor': visitor,
            'layout': 'layout/_default.html'  # Define the layout template
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        visitor = get_object_or_404(PatientVisitor, pk=pk)
        form = PatientVisitorForm(request.POST, request.FILES)
        if form.is_valid():
            new_visitor = form.save(commit=False)
            new_visitor.pk = None  # This will create a new instance instead of updating the existing one
            # Exclude certain fields from being duplicated
            new_visitor.save()
            return redirect(reverse_lazy('vms:patient-visitor'))
        context = {
            'form': form,
            'visitor': visitor,
            'layout': 'layout/_default.html'  # Define the layout template
        }
        return render(request, self.template_name, context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        context['layout'] = 'layout/_default.html'  # Define the layout template
        KTTheme.addJavascriptFile('js/custom/vms/add-patientvisitor.js')
        return context

class DetailsPatientVisitorView(DetailView):
    model = PatientVisitor
    template_name = 'vms/patientvisitor/view-patientvisitor.html'
    permission_code = 'view-patient-visitor'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(PatientVisitor, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context

class DeletePatientVisitorView(DeleteView):
    model = PatientVisitor
    template_name = 'vms/patientvisitor/delete-patientvisitor.html'
    success_url = reverse_lazy('vms:patient-visitor')
    permission_code = 'delete-patient-visitor'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(PatientVisitor, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context

class CareTakerHomeView(ListView):
    model = PatientCaretaker
    template_name = 'vms/caretaker/home-caretaker.html'
    context_object_name = 'caretaker_list'
    permission_code = 'caretaker-home'

    def get_queryset(self):
        return PatientCaretaker.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        KTTheme.addVendor('datatables')
        KTTheme.addJavascriptFile('js/custom/vms/datatable.js')
        return context

class AddCareTaker(CreateView):
    model = PatientCaretaker
    form_class = CareTakerForm
    template_name = 'vms/caretaker/add-caretaker.html'
    success_url = reverse_lazy('vms:caretaker')
    permission_code = 'add-caretaker'

    def form_valid(self, form):
        form.instance.createdby = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        KTTheme.addJavascriptFile('js/custom/vms/add-caretaker.js')
        return context

class UpdateCareTaker(UpdateView):
    model = PatientCaretaker
    form_class = CareTakerForm
    template_name = 'vms/caretaker/update-caretaker.html'
    success_url = reverse_lazy('vms:caretaker-home')
    permission_code = 'update-caretaker'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(PatientCaretaker, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        KTTheme.addJavascriptFile('js/custom/vms/update-visitor.js')
        return context

class DuplicateCareTakerView(View):
    template_name = 'vms/caretaker/duplicate-caretaker.html'
    permission_code = 'duplicate-caretaker'

    def get(self, request, pk):
        visitor = get_object_or_404(PatientCaretaker, pk=pk)
        form = CareTakerForm(instance=visitor)
        # Clear the fields during form load
        form.initial['visitor_checkin'] = None
        form.initial['visitor_checkout'] = None
        form.initial['issued_card_number'] = None
        form.initial['remarks'] = None
        context = {
            'form': form,
            'visitor': visitor,
            'layout': 'layout/_default.html'  # Define the layout template
        }
        return render(request, self.template_name, context)

    def post(self, request, pk):
        visitor = get_object_or_404(PatientCaretaker, pk=pk)
        form = CareTakerForm(request.POST, request.FILES)
        if form.is_valid():
            new_visitor = form.save(commit=False)
            new_visitor.pk = None  # This will create a new instance instead of updating the existing one
            new_visitor.save()
            return redirect(reverse_lazy('vms:caretaker-home'))
        context = {
            'form': form,
            'visitor': visitor,
            'layout': 'layout/_default.html'  # Define the layout template
        }
        return render(request, self.template_name, context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        context['layout'] = 'layout/_default.html'  # Define the layout template
        KTTheme.addJavascriptFile('js/custom/vms/add-caretaker.js')
        return context

class DetailsCareTakerView(DetailView):
    model = PatientCaretaker
    template_name = 'vms/caretaker/view-caretaker.html'
    permission_code = 'view-caretaker'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(PatientCaretaker, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context

class DeleteCareTakerView(DeleteView):
    model = PatientCaretaker
    template_name = 'vms/caretaker/delete-caretaker.html'
    success_url = reverse_lazy('vms:caretaker')
    permission_code = 'delete-caretaker'

    def get_object(self):
        id = self.kwargs.get('pk')
        return get_object_or_404(PatientCaretaker, id=id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context