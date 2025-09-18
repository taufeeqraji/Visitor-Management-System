from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.urls import reverse
from cms.models import HospitalLocation, Nationality, VisitPurposeType, DocumentType, IssuedCardType, VisitorRelationType, City, Status


# Model for patient room details
class PatientRoomDetails(models.Model):
    location = models.ForeignKey(HospitalLocation, on_delete=models.SET_NULL, blank=True, null=True)
    floor = models.CharField(blank=True, null=True, max_length=20)
    room_number = models.CharField(unique=True, blank=True, null=True, max_length=10)
    room_type = models.CharField(blank=True, null=True, max_length=20)
    room_unit = models.CharField(blank=True, null=True, max_length=60)
    room_status = models.CharField(blank=True, null=True, max_length=20)
    patient_MRN = models.CharField(blank=True, null=True, max_length=20)
    patient_name = models.CharField(blank=True, null=True, max_length=200)
    patient_age = models.CharField(blank=True, null=True, max_length=20)
    nationality = models.ForeignKey(Nationality, on_delete=models.SET_NULL, blank=True, null=True)
    visitor_allowed = models.IntegerField(blank=True, null=True)
    patient_remarks = models.TextField(null=True, blank=True)
    updated = models.DateTimeField(auto_now=True)
    created = models.DateTimeField(auto_now_add=True)
    createdby = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return self.room_number


# Model for business visitors
class BusinessVisitor(models.Model):
    visitor_name = models.CharField(max_length=200)
    visitor_contact = models.CharField(max_length=15)
    visiting_area = models.CharField(max_length=15)
    visiting_purpose = models.ForeignKey(VisitPurposeType, on_delete=models.SET_NULL, blank=True, null=True)
    receive_id = models.ForeignKey(DocumentType, on_delete=models.SET_NULL, blank=True, null=True)
    issued_card = models.ForeignKey(IssuedCardType, on_delete=models.SET_NULL, blank=True, null=True)
    issued_card_number = models.CharField(max_length=5)
    visitor_checkin = models.CharField(max_length=50, blank=True, null=True)
    visitor_checkout = models.CharField(max_length=50, blank=True, null=True)
    attachment = models.FileField(upload_to='vms/data/BusinessVisitor', default='media/misc/image.png', blank=True)
    remarks = models.TextField(null=True, blank=True)
    updated = models.DateTimeField(auto_now=True)
    created = models.DateTimeField(auto_now_add=True)
    createdby = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return self.visitor_name

# Model for patient visitors
class PatientVisitor(models.Model):
    visitor_name = models.CharField(max_length=200)
    visitor_contact = models.CharField(max_length=15)
    visitor_relation = models.ForeignKey(VisitorRelationType, on_delete=models.SET_NULL, blank=True, null=True)
    visiting_area = models.ForeignKey(PatientRoomDetails, on_delete=models.SET_NULL, blank=True, null=True)
    receive_id = models.ForeignKey(DocumentType, on_delete=models.SET_NULL, blank=True, null=True)
    issued_card = models.ForeignKey(IssuedCardType, on_delete=models.SET_NULL, blank=True, null=True)
    issued_card_number = models.CharField(max_length=5)
    visitor_checkin = models.CharField(max_length=50, blank=True, null=True)
    visitor_checkout = models.CharField(max_length=50, blank=True, null=True)
    attachment = models.FileField(upload_to='vms/data/PatientVisitor', default='media/misc/image.png', null=True, blank=True)
    remarks = models.TextField(null=True, blank=True)
    updated = models.DateTimeField(auto_now=True)
    created = models.DateTimeField(auto_now_add=True)
    createdby = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return self.visitor_name

    # Model for patient caretakers
class PatientCaretaker(models.Model):
    caretaker_name = models.CharField(max_length=200)
    caretaker_contact = models.CharField(max_length=15)
    caretaker_relation = models.ForeignKey(VisitorRelationType, on_delete=models.SET_NULL, blank=True, null=True)
    visiting_area = models.ForeignKey(PatientRoomDetails, on_delete=models.SET_NULL, blank=True, null=True)
    receive_id = models.ForeignKey(DocumentType, on_delete=models.SET_NULL, blank=True, null=True)
    issued_card = models.ForeignKey(IssuedCardType, on_delete=models.SET_NULL, blank=True, null=True)
    issued_card_number = models.CharField(max_length=5)
    visitor_checkin = models.CharField(max_length=50, blank=True, null=True)
    visitor_checkout = models.CharField(max_length=50, blank=True, null=True)
    attachment = models.FileField(upload_to='vms/data/PatientCaretaker', default='media/misc/image.png', null=True, blank=True)
    caretaker_plate_source = models.ForeignKey(City, on_delete=models.SET_NULL, blank=True, null=True)
    caretaker_vehicle_category = models.CharField(max_length=50, null=True, blank=True)
    caretaker_vehicle_number = models.CharField(max_length=10, null=True, blank=True)
    caretaker_status = models.ForeignKey(Status, on_delete=models.SET_NULL, blank=True, null=True)
    remarks = models.TextField(null=True, blank=True)
    updated = models.DateTimeField(auto_now=True)
    created = models.DateTimeField(auto_now_add=True)
    createdby = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return f"{self.caretaker_name} - {self.visiting_area}"
