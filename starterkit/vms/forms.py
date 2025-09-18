from django import forms
from .import models
from .models import PatientVisitor
from django.core.exceptions import ValidationError


class PatientRoomForm(forms.ModelForm):
    class Meta:
        model = models.PatientRoomDetails
        fields = ['location', 'floor', 'room_number', 'room_type', 'room_unit', 'room_status', 'patient_MRN', 'patient_name', 'patient_age', 'nationality', 'visitor_allowed', 'patient_remarks']
        widgets = {
            'location': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'vmslocations', 'data-control': 'select2', 'data-placeholder': 'Select Location', 'placeholder': 'Enter location'}),
            'floor': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'floor',  'id': 'floatingInput1', 'placeholder': 'Enter floor'}),
            'room_number': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'room_number', 'id': 'floatingInput1', 'placeholder': 'Enter room number'}),
            'room_type': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'room_type', 'id': 'floatingInput1', 'placeholder': 'Enter room type'}),
            'room_unit': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'room_type', 'id': 'floatingInput1', 'placeholder': 'Enter room type'}),
            'room_status': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'room_status', 'id': 'floatingInput1', 'placeholder': 'Enter room status'}),
            'patient_MRN': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'patient_MRN', 'id': 'floatingInput1', 'placeholder': 'Enter MRN'}),
            'patient_name': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'patient_name', 'id': 'floatingInput1', 'placeholder': 'Enter patient name'}),
            'patient_age': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'patient_age', 'id': 'floatingInput1', 'placeholder': 'Enter patient age'}),
            'nationality': forms.Select(attrs={'class': 'form-select form-select-solid fw-bold', 'name': 'nationality', 'data-control': 'select2', 'data-placeholder': 'Select Nationality', 'placeholder': 'Patient Nationality'}),
            'visitor_allowed': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'visitor_allowed', 'id': 'floatingInput1', 'value': '4', 'placeholder': 'Enter visitor allowed'}),
            'patient_remarks': forms.Textarea(attrs={'class': 'form-control form-control-solid', 'name': 'remarks', 'placeholder': 'Enter patient remarks'}),
        }

class PatientDataUploadForm(forms.Form):
    file = forms.FileField()

    def clean_file(self):
        file = self.cleaned_data.get('file')
        if not file.name.endswith('.xlsx'):
            raise forms.ValidationError('Invalid file type. Only Excel files (.xlsx) are allowed.')
        return file

class BusinessVisitorForm(forms.ModelForm):
    class Meta:
        model = models.BusinessVisitor
        fields = ['visitor_name', 'visitor_contact','visiting_area','visiting_purpose','receive_id',
                  'issued_card' , 'issued_card_number', 'visitor_checkin', 'visitor_checkout', 'attachment', 'remarks']
        widgets = {
            'visitor_name': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'visitor_name',  'id': 'floatingInput1', 'placeholder': 'Enter Visitro Name'}),
            'visitor_contact': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'visitor_contact',  'id': 'floatingInput1', 'placeholder': 'Enter visitor contact'}),
            'visiting_area': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'visiting_area',  'id': 'floatingInput1', 'placeholder': 'Enter visiting area'}),
            'visiting_purpose': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'visiting_area', 'data-control': 'select2', 'data-placeholder': 'Select Visiting Purpose', 'placeholder': 'Enter Visiting Purpose'}),
            'receive_id': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'received_id', 'data-control': 'select2', 'data-placeholder': 'Select Received ID', 'placeholder': 'Enter Received ID'}),
            'issued_card': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'issued_badge', 'data-control': 'select2', 'data-placeholder': 'Select Card Type', 'placeholder': 'Enter Card Type'}),
            'issued_card_number': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'issued_badge_number',  'id': 'floatingInput1',  'placeholder': 'Enter issued badge number'}),
            'visitor_checkin': forms.TextInput(attrs={'class': 'form-control form-control-solid ps-12', 'name': 'visitor_checkin', 'id': 'visitor_checkin', 'placeholder': 'Visitor checkin'}),
            'visitor_checkout': forms.TextInput(attrs={'class': 'form-control form-control-solid ps-12', 'name': 'visitor_checkout', 'id': 'visitor_checkout', 'placeholder': 'Update Checkout Date'}),
            'attachment': forms.FileInput(attrs={'class': 'form-control form-control-solid', 'placeholder': 'Attach visitor image'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control form-control-solid', 'placeholder': 'Enter remarks'}),

        }


class PatientVisitorForm(forms.ModelForm):
    class Meta:
        model = models.PatientVisitor
        fields = ['visitor_name', 'visitor_contact','visitor_relation','visiting_area','receive_id',
                  'issued_card' , 'issued_card_number', 'visitor_checkin', 'visitor_checkout', 'attachment', 'remarks']
        widgets = {
            'visitor_name': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'visitor_name',  'id': 'floatingInput1', 'placeholder': 'Enter Visitor Name'}),
            'visitor_contact': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'visitor_contact',  'id': 'floatingInput1', 'placeholder': 'Enter visitor contact'}),
            'visitor_relation': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'visitor_relation', 'data-control': 'select2', 'data-placeholder': 'Select Relation', 'placeholder': 'Enter Visitor Relation'}),
            'visiting_area': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'visiting_area', 'data-control': 'select2', 'data-placeholder': 'Select Visiting Area', 'placeholder': 'Enter Visiting Area'}),
            'receive_id': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'received_id', 'data-control': 'select2', 'data-placeholder': 'Select Received ID', 'placeholder': 'Enter Received ID'}),
            'issued_card': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'issued_badge', 'data-control': 'select2', 'data-placeholder': 'Select Issued Card Type', 'placeholder': 'Enter Issued Card Type'}),
            'issued_card_number': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'issued_badge_number',  'id': 'floatingInput1',  'placeholder': 'Enter issued badge number'}),
            'visitor_checkin': forms.TextInput(attrs={'class': 'form-control form-control-solid ps-12', 'name': 'visitor_checkin', 'id': 'visitor_checkin', 'placeholder': 'Update Checkin'}),
            'visitor_checkout': forms.TextInput(attrs={'class': 'form-control form-control-solid ps-12', 'name': 'visitor_checkout', 'id': 'visitor_checkout', 'placeholder': 'Update Checkout'}),
            'attachment': forms.FileInput(attrs={'class': 'form-control form-control-solid', 'placeholder': 'Attach visitor image'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control form-control-solid', 'placeholder': 'Enter remarks'}),

        }

class PatientVisitorNewForm(forms.ModelForm):
    class Meta:
        model = models.PatientVisitor
        fields = ['visitor_name', 'visitor_contact', 'visitor_relation', 'visiting_area', 'receive_id',
                  'issued_card', 'issued_card_number', 'visitor_checkin', 'visitor_checkout', 'attachment', 'remarks']
        widgets = {
            'visitor_name': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'visitor_name',  'id': 'floatingInput1', 'placeholder': 'Enter Visitor Name'}),
            'visitor_contact': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'visitor_contact',  'id': 'floatingInput1', 'placeholder': 'Enter visitor contact'}),
            'visitor_relation': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'visitor_relation', 'data-control': 'select2', 'data-placeholder': 'Select Relation', 'placeholder': 'Enter Visitor Relation'}),
            'visiting_area': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'visiting_area', 'data-control': 'select2', 'data-placeholder': 'Select Visiting Area', 'placeholder': 'Enter Visiting Area'}),
            'receive_id': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'received_id', 'data-control': 'select2', 'data-placeholder': 'Select Received ID', 'placeholder': 'Enter Received ID'}),
            'issued_card': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'issued_badge', 'data-control': 'select2', 'data-placeholder': 'Select Issued Card Type', 'placeholder': 'Enter Issued Card Type'}),
            'issued_card_number': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'issued_badge_number',  'id': 'floatingInput1',  'placeholder': 'Enter issued badge number'}),
            'visitor_checkin': forms.TextInput(attrs={'class': 'form-control form-control-solid ps-12', 'name': 'visitor_checkin', 'id': 'visitor_checkin', 'placeholder': 'Update Checkin'}),
            'visitor_checkout': forms.TextInput(attrs={'class': 'form-control form-control-solid ps-12', 'name': 'visitor_checkout', 'id': 'visitor_checkout', 'placeholder': 'Update Checkout'}),
            'attachment': forms.FileInput(attrs={'class': 'form-control form-control-solid', 'placeholder': 'Attach visitor image'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control form-control-solid', 'placeholder': 'Enter remarks'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        visiting_area = cleaned_data.get('visiting_area')

        if visiting_area:
            visitor_count = PatientVisitor.objects.filter(visiting_area=visiting_area, visitor_checkout__isnull=True).count()
            if visiting_area.visitor_allowed is not None and visitor_count >= visiting_area.visitor_allowed:
                raise ValidationError(f"Maximum allowed visitors ({visiting_area.visitor_allowed}) limit reached, please contact SCC for instructions.")
        return cleaned_data

class CareTakerForm(forms.ModelForm):
    class Meta:
        model = models.PatientCaretaker
        fields = ['caretaker_name', 'caretaker_contact','caretaker_relation','visiting_area','receive_id',
                  'issued_card' , 'issued_card_number', 'caretaker_plate_source', 'caretaker_vehicle_category', 'caretaker_vehicle_number', 'visitor_checkin', 'visitor_checkout', 'caretaker_status', 'attachment', 'remarks']
        widgets = {
            'caretaker_name': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'caretaker_name',  'id': 'floatingInput1', 'placeholder': 'Enter Caretaker Name'}),
            'caretaker_contact': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'caretaker_contact',  'id': 'floatingInput1', 'placeholder': 'Enter caretaker contact'}),
            'caretaker_relation': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'caretaker_relation', 'data-control': 'select2', 'data-placeholder': 'Select Relation', 'placeholder': 'Enter Caretaker Relation'}),
            'visiting_area': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'visiting_area', 'data-control': 'select2', 'data-placeholder': 'Select Visiting Area', 'placeholder': 'Enter Visiting Area'}),
            'receive_id': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'received_id', 'data-control': 'select2', 'data-placeholder': 'Select Received ID', 'placeholder': 'Enter Received ID'}),
            'issued_card': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'issued_badge', 'data-control': 'select2', 'data-placeholder': 'Select Issued Card Type', 'placeholder': 'Enter Issued Card Type'}),
            'issued_card_number': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'issued_badge_number',  'id': 'floatingInput1',  'placeholder': 'Enter issued badge number'}),
            'caretaker_plate_source': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'caretaker_plate_source', 'data-control': 'select2', 'data-placeholder': 'Select Plate Source', 'placeholder': 'Enter Plate Source'}),
            'caretaker_vehicle_category': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'caretaker_vehicle_brand', 'id': 'floatingInput1', 'placeholder': 'Enter vehicle brand'}),
            'caretaker_vehicle_number': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'caretaker_vehicle_number', 'id': 'floatingInput1', 'placeholder': 'Enter vehicle number'}),
            'visitor_checkin': forms.TextInput(attrs={'class': 'form-control form-control-solid ps-12', 'name': 'visitor_checkin', 'id': 'visitor_checkin', 'placeholder': 'Update Checkin'}),
            'visitor_checkout': forms.TextInput(attrs={'class': 'form-control form-control-solid ps-12', 'name': 'visitor_checkout', 'id': 'visitor_checkout', 'placeholder': 'Update Checkout'}),
            'caretaker_status': forms.Select(attrs={'class': 'form-select form-control-solid fw-bold', 'name': 'caretaker_status', 'data-control': 'select2', 'data-placeholder': 'Select Caretaker Status', 'placeholder': 'Enter Caretaker Status'}),
            'attachment': forms.FileInput(attrs={'class': 'form-control form-control-solid', 'placeholder': 'Attach visitor image'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control form-control-solid', 'placeholder': 'Enter remarks'}),

        }