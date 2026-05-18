# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""

from django.db import models
from django.core.validators import RegexValidator
from django.utils import timezone
from datetime import date
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
import uuid
from ph_geography.models import Region, Province, Municipality, Barangay
from phonenumber_field.modelfields import PhoneNumberField

class CommonInfo(models.Model):
  created_at = models.DateTimeField('Created At', null=False, blank=False, auto_now_add=True, )
  updated_at = models.DateTimeField('Updated At', null=False, blank=False, auto_now=True, )
  
  class Meta:
    abstract = True

class Rank(CommonInfo):
  TYPE_CHOICES = (
    ('Officer', 'Officer'),
    ('EP', 'EP'),
    ('CHR', 'CHR'),
  )
  rank = models.CharField('Rank', max_length=100, null=False, blank=False, )
  rank_full = models.CharField('Rank Name', max_length=255, null=True, blank=True, )  
  grade = models.IntegerField('Grade', null=False, blank=False, )
  type = models.CharField('Type', max_length=255, null=False, blank=False, choices=TYPE_CHOICES, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_rank', )
  
  def __str__(self):
    return self.rank
  
  class Meta:
    verbose_name = "Rank"
    verbose_name_plural = "Ranks"
    ordering = ('created_at', )
    unique_together = ('rank', 'type', )

class BOS(CommonInfo):
  MS_CHOICES = (
    ('PA', 'PA'),
    ('PN', 'PN'),
    ('PAF', 'PAF'),
    ('TAS', 'TAS'),
    ('CHR', 'CHR'),
  )
  bos = models.CharField('Branch of Service', max_length=100, null=False, blank=False, )
  ms = models.CharField('Major Service', max_length=100, choices=MS_CHOICES, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_bos', )
  
  def __str__(self):
    return self.bos
  
  class Meta:
    verbose_name = "BOS"
    verbose_name_plural = "BOS"
    ordering = ('created_at', )
    unique_together = ('bos', 'ms', )

class Office(CommonInfo):
  office = models.CharField('Office', unique=True, max_length=255, null=False, blank=False, )
  office_name = models.CharField('Office Name', max_length=500, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_office', )
  
  def __str__(self):
    return self.office
  
  class Meta:
    verbose_name = "Office"
    verbose_name_plural = "Offices"
    ordering = ('created_at', )

class Role(CommonInfo):
  role = models.CharField('Role', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_role', )
  
  def __str__(self):
    return self.role
  
  class Meta:
    verbose_name = "Role"
    verbose_name_plural = "Roles"
    ordering = ('created_at', )

class FOS(CommonInfo):
  fos = models.CharField('FOS/MOS', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_fos', )
  
  def __str__(self):
    return self.fos
  
  class Meta:
    verbose_name = "FOS/MOS"
    verbose_name_plural = "FOS/MOS"
    ordering = ('created_at', )

class Status(CommonInfo):
  status = models.CharField('Status', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_status', )
  
  def __str__(self):
    return self.status
  
  class Meta:
    verbose_name = "Status"
    verbose_name_plural = "Statuses"
    ordering = ('created_at', )

class Ethnicity(CommonInfo):
  ethnicity = models.CharField('Ethnicity', unique=True, max_length=255, null=False, blank=False, )
  description = models.CharField('Description', max_length=500, null=True, blank=True, default=None, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_ethnicity', )
  
  def __str__(self):
    return self.ethnicity
  
  class Meta:
    verbose_name = "Ethnicity"
    verbose_name_plural = "Ethnicities"
    ordering = ('created_at', )

class Source(CommonInfo):
  source = models.CharField('Source of commission/enlistment', unique=True, max_length=255, null=False, blank=False, )
  description = models.CharField('Description', max_length=500, null=True, blank=True, default=None, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_source', )
  
  def __str__(self):
    return self.source
  
  class Meta:
    verbose_name = "Source"
    verbose_name_plural = "Sources of Commission/Enlistment"
    ordering = ('created_at', )

class MaritalStatus(CommonInfo):
  marital_status = models.CharField('Marital Status', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_maritalstatus', )
  
  def __str__(self):
    return self.marital_status
  
  class Meta:
    verbose_name = "Marital Status"
    verbose_name_plural = "Marital Statuses"
    ordering = ('created_at', )

class Relationship(CommonInfo):
  relationship = models.CharField('Relationship', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_relationship', )
  
  def __str__(self):
    return self.relationship
  
  class Meta:
    ordering = ('created_at', )
  
class Religion(CommonInfo):
  religion = models.CharField('Religion', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_religion', )
  
  def __str__(self):
    return self.religion
  
  class Meta:
    ordering = ('created_at', )

class Build(CommonInfo):
  build = models.CharField('Build', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_build', )
  
  def __str__(self):
    return self.build
  
  class Meta:
    ordering = ('created_at', )

class BloodType(CommonInfo):
  blood_type = models.CharField('BloodType', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_bloodtype', )
  
  def __str__(self):
    return self.blood_type
  
  class Meta:
    verbose_name = "Blood Type"
    verbose_name_plural = "Blood Types"
    ordering = ('created_at', )

class HairColor(CommonInfo):
  hair_color = models.CharField('HairColor', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_haircolor', )
  
  def __str__(self):
    return self.hair_color
  
  class Meta:
    verbose_name = "Hair Color"
    verbose_name_plural = "Hair Colors"
    ordering = ('created_at', )

class EyesColor(CommonInfo):
  eyes_color = models.CharField('EyesColor', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_eyescolor', )
  
  def __str__(self):
    return self.eyes_color
  
  class Meta:
    verbose_name = "Eyes Color"
    verbose_name_plural = "Eyes Colors"
    ordering = ('created_at', )

class Complexion(CommonInfo):
  complexion = models.CharField('Complexion', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_complexion', )
  
  def __str__(self):
    return self.complexion
  
  class Meta:
    ordering = ('created_at', )

class TarrifSize(CommonInfo):
  tarrif_size = models.CharField('Tarrif Size', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_tarrifsize', )
  
  def __str__(self):
    return self.tarrif_size
  
  class Meta:
    verbose_name = "Tarrif Size"
    verbose_name_plural = "Tarrif Sizes"
    ordering = ('created_at', )

class ShoeSize(CommonInfo):
  shoe_size = models.CharField('Shoe Size', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_shoesize', )
  
  def __str__(self):
    return self.shoe_size
  
  class Meta:
    verbose_name = "Shoe Size"
    verbose_name_plural = "Shoe Sizes"
    ordering = ('created_at', )

class Headgear(CommonInfo):
  headgear = models.CharField('Headgear', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_headgear', )
  
  def __str__(self):
    return self.headgear
  
  class Meta:
    ordering = ('created_at', )

class AthleticUniform(CommonInfo):
  athletic_uniform = models.CharField('Athletic Uniform', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_athleticuniform', )
  
  def __str__(self):
    return self.athletic_uniform
  
  class Meta:
    verbose_name = "Athletic Uniform"
    verbose_name_plural = "Athletic Uniforms"
    ordering = ('created_at', )

class GOU(CommonInfo):
  gou = models.CharField('General Office Uniform', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_gou', )
  
  def __str__(self):
    return self.gou
  
  class Meta:
    verbose_name = "GOU"
    verbose_name_plural = "GOUs"
    ordering = ('created_at', )

class BDU(CommonInfo):
  bdu = models.CharField('Battle Dress Uniform', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_bdu', )
  
  def __str__(self):
    return self.bdu
  
  class Meta:
    verbose_name = "BDU"
    verbose_name_plural = "BDUs"
    ordering = ('created_at', )

class APEProfile(CommonInfo):
  profile = models.CharField('Profile', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_apeprofile', )
  
  def __str__(self):
    return self.profile
  
  class Meta:
    verbose_name = "APE Profile"
    verbose_name_plural = "APE Profiles"
    ordering = ('created_at', )

class PFTPurpose(CommonInfo):
  purpose = models.CharField('Purpose', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_pftpurpose', )
  
  def __str__(self):
    return self.purpose
  
  class Meta:
    verbose_name = "PFT Purpose"
    verbose_name_plural = "PFT Purposes"
    ordering = ('created_at', )

class PFTRemarks(CommonInfo):
  remarks = models.CharField('Remarks', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_pftremarks', )
  
  def __str__(self):
    return self.remarks
  
  class Meta:
    verbose_name = "PFT Remarks"
    verbose_name_plural = "PFT Remarkss"
    ordering = ('created_at', )

class Designation(CommonInfo):
  designation = models.CharField('Designation', unique=True, max_length=255, null=False, blank=False, )
  category = models.CharField('Category', max_length=255, default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_designation', )
  
  def __str__(self):
    return self.designation
  
  class Meta:
    ordering = ('created_at', )

class Course(CommonInfo):
  course = models.CharField('Course', unique=True, max_length=255, null=False, blank=False, )
  category = models.CharField('Category', max_length=255, default=None, null=True, blank=True, )
  description = models.CharField('Description', max_length=255, default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_course', )
  
  def __str__(self):
    str = self.course
    if self.category:
      str += f' ({self.category})'
    return str
  
  class Meta:
    ordering = ('created_at', )

class AwardType(CommonInfo):
  type = models.CharField('Type of award', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_awardtype', )
  
  def __str__(self):
    return self.type
  
  class Meta:
    verbose_name        = "Award Type"
    verbose_name_plural = "Award Types"
    ordering = ('created_at', )

class ServiceCategory(CommonInfo):
  category = models.CharField('Category', unique=True, max_length=255, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_servicecategory', )
  
  def __str__(self):
    return self.category
  
  class Meta:
    verbose_name        = "Service Category"
    verbose_name_plural = "Service Categories"
    ordering = ('created_at', )


class Profile(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  rank = models.ForeignKey(Rank, verbose_name='Rank', default=None, null=True, blank=True, related_name='profile_rank', on_delete=models.RESTRICT, )
  user = models.OneToOneField(User, on_delete=models.CASCADE)
  middle_name = models.CharField('Middle Name', max_length=100, default=None, null=True, blank=True, )
  ext_name = models.CharField('Extension Name', max_length=100, default=None, null=True, blank=True, )
  afpsn = models.CharField('AFPSN', max_length=20, default=None, null=True, blank=True, )
  fos = models.ForeignKey(FOS, verbose_name='FOS/MOS', default=None, null=True, blank=True, related_name='profile_fos', on_delete=models.RESTRICT, )
  bos = models.ForeignKey(BOS, verbose_name='BOS', default=None, null=True, blank=True, related_name='profile_bos', on_delete=models.RESTRICT, )
  status = models.ForeignKey(Status, verbose_name='Status', default=None, null=True, blank=True, related_name='profile_status', on_delete=models.RESTRICT, )
  
  contact_number = PhoneNumberField(verbose_name='Contact Number', default=None, null=True, blank=True, )
  dob = models.DateField(verbose_name='Date of Birth', default=None, null=True, blank=True, )
    
  pob_region = models.ForeignKey(Region, verbose_name='Region (Place of Birth)', default=None, null=True, blank=True, related_name='profile_pob_region', on_delete=models.RESTRICT)
  pob_province = models.ForeignKey(Province, verbose_name='Province (Place of Birth)', default=None, null=True, blank=True, related_name='profile_pob_province', on_delete=models.RESTRICT)
  pob_municipality = models.ForeignKey(Municipality, verbose_name='Municipality (Place of Birth)', default=None, null=True, blank=True, related_name='profile_pob_municipality', on_delete=models.RESTRICT)
  pob_barangay = models.ForeignKey(Barangay, verbose_name='Barangay (Place of Birth)', default=None, null=True, blank=True, related_name='profile_pob_barangay', on_delete=models.RESTRICT)
  pob_address = models.CharField(verbose_name='House Nr, Street (Place of Birth)', max_length=255, default=None, null=True, blank=True, )
  pob_zip_code = models.CharField(verbose_name='ZIP Code (Place of Birth)', max_length=4, default=None, null=True, blank=True, validators=[RegexValidator(regex=r'^\d+$', message='Only numbers are allowed')])
  
  ethnicity = models.ForeignKey(Ethnicity, verbose_name='Ethnicity', default=None, null=True, blank=True, on_delete=models.RESTRICT)
  date_entered = models.DateField(verbose_name='Date entered military service', default=None, null=True, blank=True, )
  source = models.ForeignKey(Source, verbose_name='Sources of commission/enlistment', default=None, null=True, blank=True, on_delete=models.RESTRICT)
  doc = models.DateField(verbose_name='Date of commission/enlistment', default=None, null=True, blank=True, )
  dolp = models.DateField(verbose_name='Date of last promotion', default=None, null=True, blank=True, )
  docr = models.DateField(verbose_name='Date of compulsory retirement', default=None, null=True, blank=True, )
  
  marital_status = models.ForeignKey(MaritalStatus, verbose_name='Marital Status', default=None, null=True, blank=True, on_delete=models.RESTRICT)
  
  office = models.ForeignKey(Office, verbose_name='Office', default=None, null=True, blank=True, related_name='profile_office', on_delete=models.RESTRICT, )
  role = models.ForeignKey(Role, verbose_name='Role', default=None, null=True, blank=True, related_name='profile_role', on_delete=models.RESTRICT, )
  picture = models.ImageField('Picture', default='default-profile-user.png', upload_to='pictures', null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_profile', )

  def __str__(self):
    str = ""
    if self.rank:
      str += self.rank.rank + " "
    if self.user.first_name:
      str += self.user.first_name + " "
    if self.middle_name:
      initials = ''.join(name[0].upper() for name in self.middle_name.split())
      str += initials + " "
    if self.user.last_name:
      str += self.user.last_name + " "
    if self.bos:
      str += self.bos.bos + " "
    if self.rank and self.rank.type == "Officer":
      str = str.upper()
    return f"{str.strip()}"
  
  @property
  def str_no_bos(self):
    str = ""
    if self.rank:
      str += self.rank.rank + " "
    if self.user.first_name:
      str += self.user.first_name + " "
    if self.middle_name:
      str += self.middle_name + " "
    if self.user.last_name:
      str += self.user.last_name + " "
    if self.ext_name:
      str += self.ext_name + " "
    if self.afpsn:
      str += self.afpsn + " "
    if self.rank and self.rank.type == "Officer":
      str = str.upper()
    return f"{str.strip()}"
  
  @property
  def age(self):
    if self.dob:
      today = date.today()
      dob = self.dob
      
      age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
      return age
    return None
  
  @property
  def doret(self):
  
    if not self.dob or self.bos is None:
      return None
    bos = self.bos.bos
    retirement_age = 60 if any(str(bos).startswith(pref) for pref in ('MC', 'JAGS', 'CHS', 'PROF', )) else 57
    try:
      return self.dob.replace(year=self.dob.year + retirement_age)
    except ValueError:
      return date(self.dob.year + retirement_age, 2, 28)
  
  @property
  def length_service(self):
    if self.doc:
      today = date.today()
      doc = self.doc
      
      length_service = today.year - doc.year - ((today.month, today.day) < (doc.month, doc.day))
      return length_service
    return None
  
  @property
  def get_ape(self):
    return APE.objects.filter(user=self.user).all()

  @property
  def get_pft(self):
    return PFT.objects.filter(user=self.user).all()

  @property
  def get_duty_assignment(self):
    return DutyAssignment.objects.filter(user=self.user).all()

  @property
  def get_additional_duty(self):
    return AdditionalDuty.objects.filter(user=self.user).all()

  @property
  def get_special_duty(self):
    return SpecialDuty.objects.filter(user=self.user).all()

  @property
  def get_previous_assignments(self):
    return AssignmentHistory.objects.filter(user=self.user).all()

  @property
  def get_civilian_education(self):
    return CivilianEducation.objects.filter(user=self.user).all()

  @property
  def get_civilian_training(self):
    return CivilianTraining.objects.filter(user=self.user).all()

  @property
  def get_career_course(self):
    return CareerCourse.objects.filter(user=self.user).all()

  @property
  def get_noncareer_course(self):
    return NonCareerCourse.objects.filter(user=self.user).all()

  @property
  def get_awards(self):
    return Award.objects.filter(user=self.user).all()

  @property
  def get_military_awards(self):
    return MilitaryAward.objects.filter(user=self.user).all()

  @property
  def get_civilian_awards(self):
    return CivilianAward.objects.filter(user=self.user).all()

  @property
  def get_statement_of_service(self):
    return StatementOfService.objects.filter(user=self.user).all()

  @property
  def get_dependents(self):
    return Dependent.objects.filter(user=self.user).all()

  @property
  def get_beneficiaries(self):
    return Beneficiary.objects.filter(user=self.user).all()

  @property
  def get_spouse(self):
    return Spouse.objects.filter(user=self.user).all()

  @property
  def get_next_of_kin(self):
    return EmergencyPerson.objects.filter(user=self.user).all()

  
  
    
  
  class Meta:
    verbose_name        = "Profile"
    verbose_name_plural = "Profiles"
    ordering = ('created_at', )

class Address(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.OneToOneField(User, on_delete=models.CASCADE)
  
  permanent_region = models.ForeignKey(Region, verbose_name='Region (Permanent)', default=None, null=True, blank=True, related_name='address_permanent_region', on_delete=models.RESTRICT)
  permanent_province = models.ForeignKey(Province, verbose_name='Province (Permanent)', default=None, null=True, blank=True, related_name='address_permanent_province', on_delete=models.RESTRICT)
  permanent_municipality = models.ForeignKey(Municipality, verbose_name='Municipality (Permanent)', default=None, null=True, blank=True, related_name='address_permanent_municipality', on_delete=models.RESTRICT)
  permanent_barangay = models.ForeignKey(Barangay, verbose_name='Barangay (Permanent)', default=None, null=True, blank=True, related_name='address_permanent_barangay', on_delete=models.RESTRICT)
  permanent_address = models.CharField(verbose_name='House Nr, Street (Permanent)', max_length=255, default=None, null=True, blank=True, )
  permanent_zip_code = models.CharField(verbose_name='ZIP Code (Permanent)', max_length=4, default=None, null=True, blank=True, validators=[RegexValidator(regex=r'^\d+$', message='Only numbers are allowed')])
  
  present_region = models.ForeignKey(Region, verbose_name='Region (Present)', default=None, null=True, blank=True, related_name='address_present_region', on_delete=models.RESTRICT)
  present_province = models.ForeignKey(Province, verbose_name='Province (Present)', default=None, null=True, blank=True, related_name='address_present_province', on_delete=models.RESTRICT)
  present_municipality = models.ForeignKey(Municipality, verbose_name='Municipality (Present)', default=None, null=True, blank=True, related_name='address_present_municipality', on_delete=models.RESTRICT)
  present_barangay = models.ForeignKey(Barangay, verbose_name='Barangay (Present)', default=None, null=True, blank=True, related_name='address_present_barangay', on_delete=models.RESTRICT)
  present_address = models.CharField(verbose_name='House Nr, Street (Present)', max_length=255, default=None, null=True, blank=True, )
  present_zip_code = models.CharField(verbose_name='ZIP Code (Present)', max_length=4, default=None, null=True, blank=True, validators=[RegexValidator(regex=r'^\d+$', message='Only numbers are allowed')])
  
  office_region = models.ForeignKey(Region, verbose_name='Region (Office)', default=None, null=True, blank=True, related_name='address_office_region', on_delete=models.RESTRICT)
  office_province = models.ForeignKey(Province, verbose_name='Province (Office)', default=None, null=True, blank=True, related_name='address_office_province', on_delete=models.RESTRICT)
  office_municipality = models.ForeignKey(Municipality, verbose_name='Municipality (Office)', default=None, null=True, blank=True, related_name='address_office_municipality', on_delete=models.RESTRICT)
  office_barangay = models.ForeignKey(Barangay, verbose_name='Barangay (Office)', default=None, null=True, blank=True, related_name='address_office_barangay', on_delete=models.RESTRICT)
  office_address = models.CharField(verbose_name='House Nr, Street (Office)', max_length=255, default=None, null=True, blank=True, )
  office_zip_code = models.CharField(verbose_name='ZIP Code (Office)', max_length=4, default=None, null=True, blank=True, validators=[RegexValidator(regex=r'^\d+$', message='Only numbers are allowed')])
  
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_address', )
  
  class Meta:
    verbose_name        = "Address"
    verbose_name_plural = "Addresses"
    ordering = ('created_at', )

class Spouse(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.OneToOneField(User, on_delete=models.CASCADE)
  
  name = models.CharField('Name', max_length=255, default=None, null=True, blank=True, )  
  contact_number = PhoneNumberField(verbose_name='Contact Number', default=None, null=True, blank=True, )
  dob = models.DateField(verbose_name='Date of Birth', default=None, null=True, blank=True, )
  pob_region = models.ForeignKey(Region, verbose_name='Region (Spouse)', default=None, null=True, blank=True, related_name='spouse_pob_region', on_delete=models.RESTRICT)
  pob_province = models.ForeignKey(Province, verbose_name='Province (Spouse)', default=None, null=True, blank=True, related_name='spouse_pob_province', on_delete=models.RESTRICT)
  pob_municipality = models.ForeignKey(Municipality, verbose_name='Municipality (Spouse)', default=None, null=True, blank=True, related_name='spouse_pob_municipality', on_delete=models.RESTRICT)
  pob_barangay = models.ForeignKey(Barangay, verbose_name='Barangay (Spouse)', default=None, null=True, blank=True, related_name='spouse_pob_barangay', on_delete=models.RESTRICT)
  pob_address = models.CharField(verbose_name='House Nr, Street (Spouse)', max_length=255, default=None, null=True, blank=True, )
  pob_zip_code = models.CharField(verbose_name='ZIP Code (Spouse)', max_length=4, default=None, null=True, blank=True, validators=[RegexValidator(regex=r'^\d+$', message='Only numbers are allowed')])  
  date_marriage = models.DateField(verbose_name='Date of Marriage', default=None, null=True, blank=True, )
  pom_region = models.ForeignKey(Region, verbose_name='Region (Place of Marriage)', default=None, null=True, blank=True, related_name='spouse_pom_region', on_delete=models.RESTRICT)
  pom_province = models.ForeignKey(Province, verbose_name='Province (Place of Marriage)', default=None, null=True, blank=True, related_name='spouse_pom_province', on_delete=models.RESTRICT)
  pom_municipality = models.ForeignKey(Municipality, verbose_name='Municipality (Place of Marriage)', default=None, null=True, blank=True, related_name='spouse_pom_municipality', on_delete=models.RESTRICT)
  pom_barangay = models.ForeignKey(Barangay, verbose_name='Barangay (Place of Marriage)', default=None, null=True, blank=True, related_name='spouse_pom_barangay', on_delete=models.RESTRICT)
  pom_address = models.CharField(verbose_name='House Nr, Street (Place of Marriage)', max_length=255, default=None, null=True, blank=True, )
  pom_zip_code = models.CharField(verbose_name='ZIP Code (Place of Marriage)', max_length=4, default=None, null=True, blank=True, validators=[RegexValidator(regex=r'^\d+$', message='Only numbers are allowed')])  
  occupation = models.CharField('Occupation', max_length=255, default=None, null=True, blank=True, )
  work_region = models.ForeignKey(Region, verbose_name='Region (Spouse Occupation)', default=None, null=True, blank=True, related_name='spouse_work_region', on_delete=models.RESTRICT)
  work_province = models.ForeignKey(Province, verbose_name='Province (Spouse Occupation)', default=None, null=True, blank=True, related_name='spouse_work_province', on_delete=models.RESTRICT)
  work_municipality = models.ForeignKey(Municipality, verbose_name='Municipality (Spouse Occupation)', default=None, null=True, blank=True, related_name='spouse_work_municipality', on_delete=models.RESTRICT)
  work_barangay = models.ForeignKey(Barangay, verbose_name='Barangay (Spouse Occupation)', default=None, null=True, blank=True, related_name='spouse_work_barangay', on_delete=models.RESTRICT)
  work_address = models.CharField(verbose_name='House Nr, Street (Spouse Occupation)', max_length=255, default=None, null=True, blank=True, )
  work_zip_code = models.CharField(verbose_name='ZIP Code (Spouse Occupation)', max_length=4, default=None, null=True, blank=True, validators=[RegexValidator(regex=r'^\d+$', message='Only numbers are allowed')])
  
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_spouse', )
  
  class Meta:
    ordering = ('created_at', )

class EmergencyPerson(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.OneToOneField(User, on_delete=models.CASCADE)
  
  name = models.CharField('Name', max_length=255, default=None, null=True, blank=True, )  
  relationship = models.ForeignKey(Relationship, verbose_name='Relationship', default=None, null=True, blank=True, on_delete=models.RESTRICT)  
  number = PhoneNumberField(verbose_name='Contact Number', default=None, null=True, blank=True, )
  email = models.EmailField(verbose_name='Email address', default=None, null=True, blank=True, )
  region = models.ForeignKey(Region, verbose_name='Region (Contact Person)', default=None, null=True, blank=True, related_name='emergencyperson_region', on_delete=models.RESTRICT)
  province = models.ForeignKey(Province, verbose_name='Province (Contact Person)', default=None, null=True, blank=True, related_name='emergencyperson_province', on_delete=models.RESTRICT)
  municipality = models.ForeignKey(Municipality, verbose_name='Municipality (Contact Person)', default=None, null=True, blank=True, related_name='emergencyperson_municipality', on_delete=models.RESTRICT)
  barangay = models.ForeignKey(Barangay, verbose_name='Barangay (Contact Person)', default=None, null=True, blank=True, related_name='emergencyperson_barangay', on_delete=models.RESTRICT)
  address = models.CharField(verbose_name='House Nr, Street (Contact Person)', max_length=255, default=None, null=True, blank=True, )
  zip_code = models.CharField(verbose_name='ZIP Code (Contact Person)', max_length=4, default=None, null=True, blank=True, validators=[RegexValidator(regex=r'^\d+$', message='Only numbers are allowed')])
  
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_emergencyperson', )
  
  class Meta:
    verbose_name        = "Emergency Person"
    verbose_name_plural = "Emergency Persons"
    ordering = ('created_at', )

class Characteristic(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.OneToOneField(User, on_delete=models.CASCADE) 
  SEX_CHOICES = (
    ('Male', 'Male'),
    ('Female', 'Female'),
  )
  sex = models.CharField(verbose_name='Sex', max_length=10, choices=SEX_CHOICES, default=None, null=True, blank=True, )
  religion = models.ForeignKey(Religion, verbose_name='Religion', default=None, null=True, blank=True, related_name='characteristic_religion', on_delete=models.RESTRICT, )
  build = models.ForeignKey(Build, verbose_name='Build', default=None, null=True, blank=True, related_name='characteristic_build', on_delete=models.RESTRICT, )
  blood_type = models.ForeignKey(BloodType, verbose_name='Blood Type', default=None, null=True, blank=True, related_name='characteristic_blood_type', on_delete=models.RESTRICT, )
  hair_color = models.ForeignKey(HairColor, verbose_name='Hair Color', default=None, null=True, blank=True, related_name='characteristic_hair_color', on_delete=models.RESTRICT, )
  eyes_color = models.ForeignKey(EyesColor, verbose_name='Eyes Color', default=None, null=True, blank=True, related_name='characteristic_eyes_color', on_delete=models.RESTRICT, )
  complexion = models.ForeignKey(Complexion, verbose_name='Complexion', default=None, null=True, blank=True, related_name='characteristic_complexion', on_delete=models.RESTRICT, )
  marks = models.CharField('Distinguishing marks/features', max_length=255, default=None, null=True, blank=True, )
  height = models.DecimalField('Height (in cm)', max_digits=5, decimal_places=2, default=None, null=True, blank=True, )
  weight = models.DecimalField('Weight (in kg)', max_digits=5, decimal_places=2, default=None, null=True, blank=True, )  
  tarrif_size = models.ForeignKey(TarrifSize, verbose_name='Tarrif Size', default=None, null=True, blank=True, related_name='characteristic_tarrif_size', on_delete=models.RESTRICT, )
  shoe_size = models.ForeignKey(ShoeSize, verbose_name='Shoe Size', default=None, null=True, blank=True, related_name='characteristic_shoe_size', on_delete=models.RESTRICT, )
  headgear = models.ForeignKey(Headgear, verbose_name='Headgear', default=None, null=True, blank=True, related_name='characteristic_headgear', on_delete=models.RESTRICT, )
  athletic_uniform = models.ForeignKey(AthleticUniform, verbose_name='Athletic Uniform', default=None, null=True, blank=True, related_name='characteristic_athletic_uniform', on_delete=models.RESTRICT, )
  gou = models.ForeignKey(GOU, verbose_name='General Office Uniform', default=None, null=True, blank=True, related_name='characteristic_gou', on_delete=models.RESTRICT, )
  bdu = models.ForeignKey(BDU, verbose_name='Battle Dress Uniform', default=None, null=True, blank=True, related_name='characteristic_bdu', on_delete=models.RESTRICT, )
  philhealth = models.CharField('Philhealth number', max_length=20, default=None, null=True, blank=True, )
  tin = models.CharField('Tax Identification Number', max_length=20, default=None, null=True, blank=True, )
  gsis = models.CharField('GSIS BP number', max_length=20, default=None, null=True, blank=True, )
  
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_characteristic', )
  
  @property
  def bmi(self):
    if self.height and self.weight and self.height > 0:
      height_float = float(self.height)
      weight_float = float(self.weight)
      
      bmi = weight_float / (height_float ** 2)
      
      return round(bmi, 2)
    return None
  
  class Meta:
    ordering = ('created_at', )

class APE(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='ape_user', on_delete=models.CASCADE, )
  date = models.DateField(verbose_name='Date taken', null=False, blank=False, )
  profile = models.ForeignKey(APEProfile, verbose_name='Profile', null=False, blank=False, related_name='ape_apeprofile', on_delete=models.RESTRICT, )  
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_ape', )
    
  class Meta:
    ordering = ('created_at', )

class PFT(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='pft_user', on_delete=models.CASCADE, )
  purpose = models.ForeignKey(PFTPurpose, verbose_name='Purpose', null=False, blank=False, related_name='pft_pftpurpose', on_delete=models.RESTRICT, )  
  date = models.DateField(verbose_name='Date taken', null=False, blank=False, )
  remarks = models.ForeignKey(PFTRemarks, verbose_name='Remarks', default=None, null=True, blank=True, related_name='pft_pftremarks', on_delete=models.RESTRICT, )  
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_pft', )
    
  class Meta:
    ordering = ('created_at', )

class DutyAssignment(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='dutyassignment_user', on_delete=models.CASCADE, )
  designation = models.ForeignKey(Designation, verbose_name='Designation', null=False, blank=False, related_name='dutyassignment_designation', on_delete=models.RESTRICT, )  
  unit = models.ForeignKey(Office, verbose_name='Unit', null=False, blank=False, related_name='dutyassignment_unit', on_delete=models.RESTRICT, )  
  date_start = models.DateField(verbose_name='Date start', null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_dutyassignment', )
    
  class Meta:
    verbose_name        = "Duty Assignment"
    verbose_name_plural = "Duty Assignments"
    ordering = ('created_at', )

class AdditionalDuty(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='additionalduty_user', on_delete=models.CASCADE, )
  designation = models.ForeignKey(Designation, verbose_name='Designation', null=False, blank=False, related_name='additionalduty_designation', on_delete=models.RESTRICT, )  
  unit = models.ForeignKey(Office, verbose_name='Unit', null=False, blank=False, related_name='additionalduty_unit', on_delete=models.RESTRICT, )  
  date_start = models.DateField(verbose_name='Date start', null=False, blank=False, )
  date_end = models.DateField(verbose_name='Date end', default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_additionalduty', )
    
  class Meta:
    verbose_name        = "Additional Duty"
    verbose_name_plural = "Additional Duties"
    ordering = ('created_at', )

class SpecialDuty(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='specialduty_user', on_delete=models.CASCADE, )
  designation = models.ForeignKey(Designation, verbose_name='Designation', null=False, blank=False, related_name='specialduty_designation', on_delete=models.RESTRICT, )  
  unit = models.ForeignKey(Office, verbose_name='Unit', null=False, blank=False, related_name='specialduty_unit', on_delete=models.RESTRICT, )  
  date_start = models.DateField(verbose_name='Date start', null=False, blank=False, )
  date_end = models.DateField(verbose_name='Date end', default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_specialduty', )
    
  class Meta:
    verbose_name        = "Special Duty"
    verbose_name_plural = "Special Duties"
    ordering = ('created_at', )

class AssignmentHistory(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='assignmenthistory_user', on_delete=models.CASCADE, )
  designation = models.ForeignKey(Designation, verbose_name='Designation', null=False, blank=False, related_name='assignmenthistory_designation', on_delete=models.RESTRICT, )  
  unit = models.ForeignKey(Office, verbose_name='Unit', null=False, blank=False, related_name='assignmenthistory_unit', on_delete=models.RESTRICT, )  
  date_start = models.DateField(verbose_name='Date start', null=False, blank=False, )
  date_end = models.DateField(verbose_name='Date end', default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_assignmenthistory', )
    
  class Meta:
    verbose_name        = "Assignment History"
    verbose_name_plural = "Assignment Histories"
    ordering = ('created_at', )

class CivilianEducation(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='civilianeducation_user', on_delete=models.CASCADE, )
  course = models.ForeignKey(Course, verbose_name='Course taken', null=False, blank=False, related_name='civilianeducation_course', on_delete=models.RESTRICT, )
  school_name = models.CharField('Name of school', max_length=500, null=False, blank=False, )
  date_completed = models.DateField(verbose_name='Date completed', default=None, null=True, blank=True, )
  rating = models.CharField('Rating', max_length=255, default=None, null=True, blank=True, )
  ranking = models.CharField('Ranking', max_length=255, default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_civilianeducation', )
    
  class Meta:
    verbose_name        = "Civilian Education"
    verbose_name_plural = "Civilian Educations"
    ordering = ('created_at', )

class CivilianTraining(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='civiliantraining_user', on_delete=models.CASCADE, )
  course = models.ForeignKey(Course, verbose_name='Course taken', null=False, blank=False, related_name='civiliantraining_course', on_delete=models.RESTRICT, )
  school_name = models.CharField('Name of school', max_length=500, null=False, blank=False, )
  date_completed = models.DateField(verbose_name='Date completed', default=None, null=True, blank=True, )
  rating = models.CharField('Rating', max_length=255, default=None, null=True, blank=True, )
  ranking = models.CharField('Ranking', max_length=255, default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_civiliantraining', )
    
  class Meta:
    verbose_name        = "Civilian Training"
    verbose_name_plural = "Civilian Trainings"
    ordering = ('created_at', )

class CareerCourse(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='careercourse_user', on_delete=models.CASCADE, )
  course = models.ForeignKey(Course, verbose_name='Course taken', null=False, blank=False, related_name='careercourse_course', on_delete=models.RESTRICT, )
  school_name = models.CharField('Name of school', max_length=500, null=False, blank=False, )
  date_completed = models.DateField(verbose_name='Date completed', default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_careercourse', )
    
  class Meta:
    verbose_name        = "Career Course"
    verbose_name_plural = "Career Courses"
    ordering = ('created_at', )

class NonCareerCourse(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='noncareercourse_user', on_delete=models.CASCADE, )
  course = models.ForeignKey(Course, verbose_name='Course taken', null=False, blank=False, related_name='noncareercourse_course', on_delete=models.RESTRICT, )
  school_name = models.CharField('Name of school', max_length=500, null=False, blank=False, )
  date_completed = models.DateField(verbose_name='Date completed', default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_noncareercourse', )
    
  class Meta:
    verbose_name        = "Non-Career Course"
    verbose_name_plural = "Non-Career Courses"
    ordering = ('created_at', )

class Award(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='award_user', on_delete=models.CASCADE, )
  date_received = models.DateField(verbose_name='Date received', null=False, blank=False, )
  type = models.ForeignKey(AwardType, verbose_name='Type of award', null=False, blank=False, related_name='award_type', on_delete=models.RESTRICT, )
  achievement = models.CharField('Achievement', max_length=500, default=None, null=True, blank=True, )
  authority = models.CharField('Authority', max_length=500, default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_award', )
    
  class Meta:
    ordering = ('created_at', )

class MilitaryAward(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='militaryaward_user', on_delete=models.CASCADE, )
  date_received = models.DateField(verbose_name='Date received', null=False, blank=False, )
  type = models.CharField('Type of Award', max_length=255, default=None, null=True, blank=True, )
  achievement = models.CharField('Achievement', max_length=500, default=None, null=True, blank=True, )
  authority = models.CharField('Authority', max_length=500, default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_militaryaward', )
    
  class Meta:
    verbose_name        = "Military Award"
    verbose_name_plural = "Military Awards"
    ordering = ('created_at', )

class CivilianAward(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='civilianaward_user', on_delete=models.CASCADE, )
  date_received = models.DateField(verbose_name='Date received', null=False, blank=False, )
  type = models.CharField('Type of Award', max_length=255, default=None, null=True, blank=True, )
  achievement = models.CharField('Achievement', max_length=500, default=None, null=True, blank=True, )
  authority = models.CharField('Authority', max_length=500, default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_civilianaward', )
    
  class Meta:
    verbose_name        = "Civilian Award"
    verbose_name_plural = "Civilian Awards"
    ordering = ('created_at', )

class StatementOfService(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='statementofservice_user', on_delete=models.CASCADE, )
  category = models.ForeignKey(ServiceCategory, verbose_name='Category', null=False, blank=False, related_name='statementofservice_category', on_delete=models.RESTRICT, )
  rank = models.ForeignKey(Rank, verbose_name='Rank', null=False, blank=False, related_name='statementofservice_rank', on_delete=models.RESTRICT, )
  authority = models.CharField('Authority', max_length=500, null=False, blank=False, )
  date_start = models.DateField(verbose_name='Date start', null=False, blank=False, )
  date_end = models.DateField(verbose_name='Date end', default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_statementofservice', )
    
  class Meta:
    verbose_name        = "Statement Of Service"
    verbose_name_plural = "Statements Of Service"
    ordering = ('created_at', )

class Dependent(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='dependent_user', on_delete=models.CASCADE, )
  relationship = models.ForeignKey(Relationship, verbose_name='Relationship', null=False, blank=False, related_name='dependent_relationship', on_delete=models.RESTRICT, )
  name = models.CharField('Name', max_length=255, null=False, blank=False, )  
  contact_number = PhoneNumberField(verbose_name='Contact Number', null=False, blank=False, )
  dob = models.DateField(verbose_name='Date of Birth', null=False, blank=False, )
  region = models.ForeignKey(Region, verbose_name='Region (Dependent)', null=False, blank=False, related_name='dependent_region', on_delete=models.RESTRICT)
  province = models.ForeignKey(Province, verbose_name='Province (Dependent)', null=False, blank=False, related_name='dependent_province', on_delete=models.RESTRICT)
  municipality = models.ForeignKey(Municipality, verbose_name='Municipality (Dependent)', null=False, blank=False, related_name='dependent_municipality', on_delete=models.RESTRICT)
  barangay = models.ForeignKey(Barangay, verbose_name='Barangay (Dependent)', null=False, blank=False, related_name='dependent_barangay', on_delete=models.RESTRICT)
  address = models.CharField(verbose_name='House Nr, Street (Dependent)', max_length=255, null=False, blank=False, )
  zip_code = models.CharField(verbose_name='ZIP Code (Dependent)', max_length=4, null=False, blank=False, validators=[RegexValidator(regex=r'^\d+$', message='Only numbers are allowed')])
  landbank = models.CharField('Landbank Bank Acct', max_length=20, default=None, null=True, blank=True, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_dependent', )
    
  class Meta:
    ordering = ('created_at', )

class Beneficiary(CommonInfo):
  uuid = models.UUIDField(default=uuid.uuid4, unique=True, null=True, blank=True)
  user = models.ForeignKey(User, verbose_name='User', null=False, blank=False, related_name='beneficiary_user', on_delete=models.CASCADE, )
  relationship = models.ForeignKey(Relationship, verbose_name='Relationship', null=False, blank=False, related_name='beneficiary_relationship', on_delete=models.RESTRICT, )
  name = models.CharField('Name', max_length=255, null=False, blank=False, )  
  contact_number = PhoneNumberField(verbose_name='Contact Number', null=False, blank=False, )
  dob = models.DateField(verbose_name='Date of Birth', null=False, blank=False, )
  region = models.ForeignKey(Region, verbose_name='Region (Beneficiary)', null=False, blank=False, related_name='beneficiary_region', on_delete=models.RESTRICT)
  province = models.ForeignKey(Province, verbose_name='Province (Beneficiary)', null=False, blank=False, related_name='beneficiary_province', on_delete=models.RESTRICT)
  municipality = models.ForeignKey(Municipality, verbose_name='Municipality (Beneficiary)', null=False, blank=False, related_name='beneficiary_municipality', on_delete=models.RESTRICT)
  barangay = models.ForeignKey(Barangay, verbose_name='Barangay (Beneficiary)', null=False, blank=False, related_name='beneficiary_barangay', on_delete=models.RESTRICT)
  address = models.CharField(verbose_name='House Nr, Street (Beneficiary)', max_length=255, null=False, blank=False, )
  zip_code = models.CharField(verbose_name='ZIP Code (Beneficiary)', max_length=4, null=False, blank=False, validators=[RegexValidator(regex=r'^\d+$', message='Only numbers are allowed')])
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_beneficiary', )
    
  class Meta:
    verbose_name        = "Beneficiary"
    verbose_name_plural = "Beneficiaries"
    ordering = ('created_at', )

class Option(CommonInfo):
  app_name = models.CharField('Application Name', max_length=255, default='App Name', null=False, blank=False, )
  app_brand = models.CharField('Application Brand', max_length=100, default='App Brand', null=False, blank=False, )
  app_description = models.TextField('Application Description', default=None, null=True, blank=True, )
  app_logo = models.ImageField('Application Logo', default='logo/default-logo.png', upload_to='logo', null=True, blank=True, )
  theme = models.CharField('Theme', max_length=100, default='dark', null=False, blank=False, )
  theme_color = models.CharField('Theme Color', max_length=100, default='navy', null=False, blank=False, )
  upload_max_size = models.IntegerField('Upload Max Size', default=0, null=False, blank=False, )
  updated_by = models.ForeignKey(User, verbose_name='Updated By', null=True, blank=True, default=None, on_delete=models.SET_NULL, related_name='updatedby_user_option', )
  
  def __str__(self):
    return self.app_brand
  
  class Meta:
    verbose_name = "Option"
    verbose_name_plural = "Options"
    ordering = ('created_at', )
