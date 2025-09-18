from django.contrib import admin
from .models import ProfileStatus, HospitalLocation, Religion, MaritalStatus, DocumentType, CompanyName, DepartmentName, GenderType, IssuedCardType, VisitPurposeType, VisitorRelationType, Nationality, Country, LeaveStatus, LeaveType, ShiftType, PatrolArea, GuardTourLocations, VehicleEngineType, VehicleBrand, City, Status

# Register your models here.

admin.site.register(CompanyName)
admin.site.register(DepartmentName)
admin.site.register(HospitalLocation)
admin.site.register(IssuedCardType)
admin.site.register(VisitPurposeType)
admin.site.register(VisitorRelationType)
admin.site.register(Nationality)
admin.site.register(Country)
admin.site.register(GenderType)
admin.site.register(ProfileStatus)
admin.site.register(Religion)
admin.site.register(MaritalStatus)
admin.site.register(DocumentType)
admin.site.register(LeaveStatus)
admin.site.register(LeaveType)
admin.site.register(ShiftType)
admin.site.register(PatrolArea)
admin.site.register(GuardTourLocations)
admin.site.register(VehicleEngineType)
admin.site.register(VehicleBrand)
admin.site.register(City)
admin.site.register(Status)
