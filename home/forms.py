from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm, SetPasswordForm, PasswordResetForm, UsernameField, UserCreationForm, UserChangeForm
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from bootstrap_modal_forms.forms import BSModalModelForm
from .models import *
from ph_geography.models import *
from dal import autocomplete

class RegistrationForm(UserCreationForm):
  password1 = forms.CharField(
      label=_("Password"),
      widget=forms.PasswordInput(attrs={'class': 'form-control'}),
  )
  password2 = forms.CharField(
      label=_("Password Confirmation"),
      widget=forms.PasswordInput(attrs={'class': 'form-control'}),
  )

  class Meta:
    model = User
    fields = ('username', 'email', )

    widgets = {
      'username': forms.TextInput(attrs={
          'class': 'form-control'
      }),
      'email': forms.EmailInput(attrs={
          'class': 'form-control'
      })
    }

class LoginForm(AuthenticationForm):
  username = UsernameField(widget=forms.TextInput(attrs={
      'class': 'form-control',
  }))
  password = forms.CharField(max_length=50, widget=forms.PasswordInput(attrs={
      'class': 'form-control'
  }))
    
  def clean_username(self):
    username = self.cleaned_data['username']
    return username
  
  def clean_password(self):
    password = self.cleaned_data['password']
    return password

class UserPasswordResetForm(PasswordResetForm):
  email = forms.EmailField(widget=forms.EmailInput(attrs={
    'class': 'form-control',
    'placeholder': 'Email'
  }))

class UserSetPasswordForm(SetPasswordForm):
    new_password1 = forms.CharField(max_length=50, widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'New Password'
    }), label="New Password")
    new_password2 = forms.CharField(max_length=50, widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Confirm New Password'
    }), label="Confirm New Password")

class UserPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(max_length=50, widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Old Password'
    }), label='Old Password')
    new_password1 = forms.CharField(max_length=50, widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'New Password'
    }), label="New Password")
    new_password2 = forms.CharField(max_length=50, widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Confirm New Password'
    }), label="Confirm New Password")

class RankModelForm(BSModalModelForm):
  TYPE_CHOICES = (
    ('', '-- S E L E C T --'),
    ('Officer', 'Officer'),
    ('EP', 'EP'),
    ('CHR', 'CHR'),
  )
  rank = forms.CharField(label='Rank', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  rank_full = forms.CharField(label='Rank Name', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  grade = forms.IntegerField(label='Grade', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  type = forms.ChoiceField(choices = TYPE_CHOICES, label="Type", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  
  class Meta:
    model = Rank
    fields = ['rank', 'rank_full', 'grade', 'type']
    
class UpdateUserForm(UserChangeForm):
  username = forms.CharField(label='Username', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'readonly': True,}), required=True)
  email = forms.EmailField(label='Email', max_length=254, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'readonly': True,}), required=True)
  is_active = forms.BooleanField(label='Is active?', widget=forms.CheckboxInput(attrs={'class': 'form-check-input ms-auto',}), required=False)
  first_name = forms.CharField(label='First Name', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  last_name = forms.CharField(label='Last Name', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  
  class Meta:
    model = User
    fields = ['username', 'email', 'first_name', 'last_name', 'is_active', ]


class CreateUserForm(UserCreationForm):
  username = forms.CharField(label='Username', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  email = forms.EmailField(label='Email', max_length=254, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  password1 = forms.CharField(label='Password', max_length=128, widget=forms.PasswordInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  password2 = forms.CharField(label='Confirm Password', max_length=128, widget=forms.PasswordInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  is_active = forms.BooleanField(label='Is active?', widget=forms.CheckboxInput(attrs={'class': 'form-check-input ms-auto',}), required=False)
  first_name = forms.CharField(label='First Name', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  last_name = forms.CharField(label='Last Name', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
    
  class Meta:
    model = User
    fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2', 'is_active', ]

class ProfileForm(forms.ModelForm):
  middle_name = forms.CharField(label='Middle Name', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  ext_name = forms.CharField(label='Extension Name', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  afpsn = forms.CharField(label='AFPSN', max_length=20, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  rank = forms.ModelChoiceField(queryset=Rank.objects.all(), label="Rank", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  bos = forms.ModelChoiceField(queryset=BOS.objects.all(), label="Branch of Service", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  office = forms.ModelChoiceField(queryset=Office.objects.all(), label="Office", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  role = forms.ModelChoiceField(queryset=Role.objects.all(), label="Role", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  
  class Meta:
    model = Profile
    fields = ['middle_name', 'ext_name', 'afpsn', 'rank', 'bos', 'picture', 'office', 'role', ]

class CreatePersonnelForm(forms.ModelForm):
  email = forms.EmailField(label='Email', max_length=254, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  first_name = forms.CharField(label='First Name', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  last_name = forms.CharField(label='Last Name', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
    
  class Meta:
    model = User
    fields = ['first_name', 'last_name', 'email', ]
    
class PersonnelForm(forms.ModelForm):
  middle_name = forms.CharField(label='Middle Name', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  ext_name = forms.CharField(label='Extension Name', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  afpsn = forms.CharField(label='AFPSN', max_length=20, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  rank = forms.ModelChoiceField(queryset=Rank.objects.all(), label="Rank", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  bos = forms.ModelChoiceField(queryset=BOS.objects.all(), label="Branch of Service", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  dob = forms.DateField(label='Date of Birth', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  
  class Meta:
    model = Profile
    fields = ['middle_name', 'ext_name', 'afpsn', 'rank', 'bos', 'office', 'dob', ]
    
class PersonnelUserForm(UserChangeForm):
  first_name = forms.CharField(label='First Name', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  last_name = forms.CharField(label='Last Name', max_length=150, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  email = forms.EmailField(label='Email', max_length=254, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  
  class Meta:
    model = User
    fields = ['first_name', 'last_name', 'email', ]

class ProfilePrimaryForm(forms.ModelForm):
  middle_name = forms.CharField(label='Middle Name', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  ext_name = forms.CharField(label='Extension Name', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  afpsn = forms.CharField(label='AFPSN', max_length=20, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  rank = forms.ModelChoiceField(queryset=Rank.objects.all(), label="Rank", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  fos = forms.ModelChoiceField(queryset=FOS.objects.all(), label="FOS/MOS", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=False)
  bos = forms.ModelChoiceField(queryset=BOS.objects.all(), label="Branch of Service", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  status = forms.ModelChoiceField(queryset=Status.objects.all(), label="Status", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  contact_number = forms.CharField(label='Contact Number', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  dob = forms.DateField(label='Date of Birth', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  pob_region = forms.ModelChoiceField(queryset=Region.objects.all(), label="Region (Place of Birth)", widget=autocomplete.ModelSelect2(url='region-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  pob_province = forms.ModelChoiceField(queryset=Province.objects.all(), label="Province (Place of Birth)", widget=autocomplete.ModelSelect2(url='pob_province-autocomplete', forward=['pob_region'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  pob_municipality = forms.ModelChoiceField(queryset=Municipality.objects.all(), label="Municipality (Place of Birth)", widget=autocomplete.ModelSelect2(url='pob_municipality-autocomplete', forward=['pob_province'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  pob_barangay = forms.ModelChoiceField(queryset=Barangay.objects.all(), label="Barangay (Place of Birth)", widget=autocomplete.ModelSelect2(url='pob_barangay-autocomplete', forward=['pob_municipality'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  pob_address = forms.CharField(label='House Nr, Street (Place of Birth)', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius',}), required=False)
  date_entered = forms.DateField(label='Date Entered Military Service', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  
  class Meta:
    model = Profile
    fields = ['middle_name', 'ext_name', 'afpsn', 'rank', 'fos', 'bos', 'status', 'contact_number', 'dob', 'pob_region', 'pob_province', 'pob_municipality', 'pob_barangay', 'pob_address', 'picture', 'date_entered', ]

class ProfileDependentForm(forms.ModelForm):
  marital_status = forms.ModelChoiceField(queryset=MaritalStatus.objects.all(), label="Marital Status", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  
  class Meta:
    model = Profile
    fields = ['marital_status', ]

class APEForm(BSModalModelForm):
  date = forms.DateField(label='Date taken', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  profile = forms.ModelChoiceField(queryset=APEProfile.objects.all(), label="Profile", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  
  class Meta:
    model = APE
    fields = ['date', 'profile']

class PFTForm(BSModalModelForm):
  purpose = forms.ModelChoiceField(queryset=PFTPurpose.objects.all(), label="Purpose", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  date = forms.DateField(label='Date taken', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  remarks = forms.ModelChoiceField(queryset=PFTRemarks.objects.all(), label="Remarks", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=False)
  
  class Meta:
    model = PFT
    fields = ['purpose', 'date', 'remarks']

class DutyAssignmentForm(BSModalModelForm):
  designation = forms.ModelChoiceField(queryset=Designation.objects.all(), label="Designation", widget=autocomplete.ModelSelect2(url='designation-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  unit = forms.ModelChoiceField(queryset=Office.objects.all(), label="Unit", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  date_start = forms.DateField(label='Date start', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  
  class Meta:
    model = DutyAssignment
    fields = ['designation', 'unit', 'date_start']

class AdditionalDutyForm(BSModalModelForm):
  designation = forms.ModelChoiceField(queryset=Designation.objects.all(), label="Designation", widget=autocomplete.ModelSelect2(url='designation-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  unit = forms.ModelChoiceField(queryset=Office.objects.all(), label="Unit", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  date_start = forms.DateField(label='Date start', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  date_end = forms.DateField(label='Date end', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=False)
  
  class Meta:
    model = AdditionalDuty
    fields = ['designation', 'unit', 'date_start', 'date_end']

class SpecialDutyForm(BSModalModelForm):
  designation = forms.ModelChoiceField(queryset=Designation.objects.all(), label="Designation", widget=autocomplete.ModelSelect2(url='designation-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  unit = forms.ModelChoiceField(queryset=Office.objects.all(), label="Unit", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  date_start = forms.DateField(label='Date start', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  date_end = forms.DateField(label='Date end', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=False)
  
  class Meta:
    model = SpecialDuty
    fields = ['designation', 'unit', 'date_start', 'date_end']

class PreviousAssignmentForm(BSModalModelForm):
  designation = forms.ModelChoiceField(queryset=Designation.objects.all(), label="Designation", widget=autocomplete.ModelSelect2(url='designation-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  unit = forms.ModelChoiceField(queryset=Office.objects.all(), label="Unit", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  date_start = forms.DateField(label='Date start', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  date_end = forms.DateField(label='Date end', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=False)
  
  class Meta:
    model = AssignmentHistory
    fields = ['designation', 'unit', 'date_start', 'date_end']

class DependentForm(BSModalModelForm):
  relationship = forms.ModelChoiceField(queryset=Relationship.objects.all(), label="Relationship", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  name = forms.CharField(label='Name', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  contact_number = forms.CharField(label='Contact Number', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  dob = forms.DateField(label='Date of Birth', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)  
  region = forms.ModelChoiceField(queryset=Region.objects.all(), label="Region (Address)", widget=autocomplete.ModelSelect2(url='region-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  province = forms.ModelChoiceField(queryset=Province.objects.all(), label="Province (Address)", widget=autocomplete.ModelSelect2(url='province-autocomplete', forward=['region'], attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  municipality = forms.ModelChoiceField(queryset=Municipality.objects.all(), label="Municipality (Address)", widget=autocomplete.ModelSelect2(url='municipality-autocomplete', forward=['province'], attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  barangay = forms.ModelChoiceField(queryset=Barangay.objects.all(), label="Barangay (Address)", widget=autocomplete.ModelSelect2(url='barangay-autocomplete', forward=['municipality'], attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  address = forms.CharField(label='House Nr, Street (Address)', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius',}), required=False)
  landbank = forms.CharField(label='Bank Account (LBP)', max_length=20, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  
  class Meta:
    model = Dependent
    fields = ['relationship', 'name', 'contact_number', 'dob', 'region', 'province', 'municipality', 'barangay', 'address', 'landbank', ]

class SpouseForm(forms.ModelForm):
  name = forms.CharField(label='Name', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  contact_number = forms.CharField(label='Contac Number', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  dob = forms.DateField(label='Date of Birth', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=False)
  pob_region = forms.ModelChoiceField(queryset=Region.objects.all(), label="Region (Place of Birth)", widget=autocomplete.ModelSelect2(url='region-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=False)
  pob_province = forms.ModelChoiceField(queryset=Province.objects.all(), label="Province (Place of Birth)", widget=autocomplete.ModelSelect2(url='pob_province-autocomplete', forward=['pob_region'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=False)
  pob_municipality = forms.ModelChoiceField(queryset=Municipality.objects.all(), label="Municipality (Place of Birth)", widget=autocomplete.ModelSelect2(url='pob_municipality-autocomplete', forward=['pob_province'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=False)
  pob_barangay = forms.ModelChoiceField(queryset=Barangay.objects.all(), label="Barangay (Place of Birth)", widget=autocomplete.ModelSelect2(url='pob_barangay-autocomplete', forward=['pob_municipality'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=False)
  pob_address = forms.CharField(label='House Nr, Street (Place of Birth)', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius',}), required=False)
  date_marriage = forms.DateField(label='Date of Marriage', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=False)
  
  class Meta:
    model = Spouse
    fields = ['name', 'contact_number', 'dob', 'pob_region', 'pob_province', 'pob_municipality', 'pob_barangay', 'pob_address', 'date_marriage', ]

class EmergencyPersonForm(forms.ModelForm):
  name = forms.CharField(label='Name', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)  
  relationship = forms.ModelChoiceField(queryset=Relationship.objects.all(), label="Relationship", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  number = forms.CharField(label='Contact Number', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  email = forms.EmailField(label='Email Address', max_length=254, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  region = forms.ModelChoiceField(queryset=Region.objects.all(), label="Region", widget=autocomplete.ModelSelect2(url='region-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  province = forms.ModelChoiceField(queryset=Province.objects.all(), label="Province", widget=autocomplete.ModelSelect2(url='province-autocomplete', forward=['region'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  municipality = forms.ModelChoiceField(queryset=Municipality.objects.all(), label="Municipality", widget=autocomplete.ModelSelect2(url='municipality-autocomplete', forward=['province'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  barangay = forms.ModelChoiceField(queryset=Barangay.objects.all(), label="Barangay", widget=autocomplete.ModelSelect2(url='barangay-autocomplete', forward=['municipality'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  address = forms.CharField(label='House Nr, Street', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius',}), required=True)
  zip_code = forms.CharField(label='Zip Code', max_length=4, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  
  class Meta:
    model = EmergencyPerson
    fields = ['name', 'relationship', 'number', 'email', 'region', 'province', 'municipality', 'barangay', 'address', 'zip_code', ]

class CharacteristicForm(forms.ModelForm):
  SEX_CHOICES = (
    ('', '-- S E L E C T --'),
    ('Male', 'Male'),
    ('Female', 'Female'),
  )
  sex = forms.ChoiceField(label='Sex', choices=SEX_CHOICES, widget=forms.Select(attrs={'class': 'form-control form-control-lg select2', 'style': 'width:100%;',}), required=True)
  religion = forms.ModelChoiceField(queryset=Religion.objects.all(), label="Religion", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  build = forms.ModelChoiceField(queryset=Build.objects.all(), label="Build", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  blood_type = forms.ModelChoiceField(queryset=BloodType.objects.all(), label="Blood Type", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  hair_color = forms.ModelChoiceField(queryset=HairColor.objects.all(), label="Hair Color", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  eyes_color = forms.ModelChoiceField(queryset=EyesColor.objects.all(), label="Eyes Color", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  complexion = forms.ModelChoiceField(queryset=Complexion.objects.all(), label="Complexion", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  marks = forms.CharField(label='Distinguishing marks/features', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  height = forms.DecimalField(label='Height (cm)', max_digits=5, decimal_places=2, widget=forms.NumberInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  weight = forms.DecimalField(label='Weight (kg)', max_digits=5, decimal_places=2, widget=forms.NumberInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  tarrif_size = forms.ModelChoiceField(queryset=TarrifSize.objects.all(), label="Tarrif Size", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  shoe_size = forms.ModelChoiceField(queryset=ShoeSize.objects.all(), label="Shoe Size", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  headgear = forms.ModelChoiceField(queryset=Headgear.objects.all(), label="Headgear", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  athletic_uniform = forms.ModelChoiceField(queryset=AthleticUniform.objects.all(), label="Athletic Uniform", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  gou = forms.ModelChoiceField(queryset=GOU.objects.all(), label="GOU", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  bdu = forms.ModelChoiceField(queryset=BDU.objects.all(), label="BDU", widget=forms.Select(attrs={'class':'form-control form-control-lg select2', 'style': 'width:100%;', }), required=True)
  philhealth = forms.CharField(label='PhilHealth number', max_length=20, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  tin = forms.CharField(label='Tax Identification Number', max_length=20, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  gsis = forms.CharField(label='GSIS BP number', max_length=20, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  
  class Meta:
    model = Characteristic
    fields = ['sex', 'religion', 'build', 'blood_type', 'hair_color', 'eyes_color', 'complexion', 'marks', 'height', 'weight', 'tarrif_size', 'shoe_size', 'headgear', 'athletic_uniform', 'gou', 'bdu', 'philhealth', 'tin', 'gsis', ]

class CivilianEducationForm(BSModalModelForm):
  course = forms.ModelChoiceField(queryset=Course.objects.all(), label="Course taken", widget=autocomplete.ModelSelect2(url='course-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  school_name = forms.CharField(label='Name of School', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  date_completed = forms.DateField(label='Date completed', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=False)
  rating = forms.CharField(label='Rating', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  ranking = forms.CharField(label='Ranking', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  
  class Meta:
    model = CivilianEducation
    fields = ['course', 'school_name', 'date_completed', 'rating', 'ranking']

class CivilianTrainingForm(BSModalModelForm):
  course = forms.ModelChoiceField(queryset=Course.objects.all(), label="Course taken", widget=autocomplete.ModelSelect2(url='course-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  school_name = forms.CharField(label='Name of School', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  date_completed = forms.DateField(label='Date completed', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=False)
  rating = forms.CharField(label='Rating', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  ranking = forms.CharField(label='Ranking', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  
  class Meta:
    model = CivilianTraining
    fields = ['course', 'school_name', 'date_completed', 'rating', 'ranking']

class CareerCourseForm(BSModalModelForm):
  course = forms.ModelChoiceField(queryset=Course.objects.all(), label="Course taken", widget=autocomplete.ModelSelect2(url='course-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  school_name = forms.CharField(label='Name of School', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  date_completed = forms.DateField(label='Date completed', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=False)
  
  class Meta:
    model = CareerCourse
    fields = ['course', 'school_name', 'date_completed']

class NonCareerCourseForm(BSModalModelForm):
  course = forms.ModelChoiceField(queryset=Course.objects.all(), label="Course taken", widget=autocomplete.ModelSelect2(url='course-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  school_name = forms.CharField(label='Name of School', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  date_completed = forms.DateField(label='Date completed', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=False)
  
  class Meta:
    model = NonCareerCourse
    fields = ['course', 'school_name', 'date_completed']

class AwardForm(BSModalModelForm):
  date_received = forms.DateField(label='Date received', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  type = forms.ModelChoiceField(queryset=AwardType.objects.all(), label="Type of award", widget=autocomplete.ModelSelect2(url='award-type-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md dal-select2', 'style': 'width:100%;', }), required=True)
  achievement = forms.CharField(label='Achievement', max_length=500, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  authority = forms.CharField(label='Authority', max_length=500, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  
  class Meta:
    model = Award
    fields = ['date_received', 'type', 'achievement', 'authority', ]

class MilitaryAwardForm(BSModalModelForm):
  date_received = forms.DateField(label='Date received', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  type = forms.CharField(label='Type of award', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  achievement = forms.CharField(label='Achievement', max_length=500, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  authority = forms.CharField(label='Authority', max_length=500, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  
  class Meta:
    model = MilitaryAward
    fields = ['date_received', 'type', 'achievement', 'authority', ]

class CivilianAwardForm(BSModalModelForm):
  date_received = forms.DateField(label='Date received', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  type = forms.CharField(label='Type of award', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  achievement = forms.CharField(label='Achievement', max_length=500, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  authority = forms.CharField(label='Authority', max_length=500, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=False)
  
  class Meta:
    model = CivilianAward
    fields = ['date_received', 'type', 'achievement', 'authority', ]

class StatementOfServiceForm(BSModalModelForm):  
  category = forms.ModelChoiceField(queryset=ServiceCategory.objects.all(), label="Category", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  rank = forms.ModelChoiceField(queryset=Rank.objects.all(), label="Rank", widget=forms.Select(attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  authority = forms.CharField(label='Authority', max_length=500, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  date_start = forms.DateField(label='Date start', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  date_end = forms.DateField(label='Date end', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=False)
  
  class Meta:
    model = StatementOfService
    fields = ['category', 'rank', 'authority', 'date_start', 'date_end']

class UploadProfilesForm(forms.Form):
  file = forms.FileField(
    label='Excel File (.xlsx)',
    widget=forms.ClearableFileInput(attrs={
      'class': 'form-control form-control-sm border border-radius-md',
      'accept': '.xlsx',
    }),
  )