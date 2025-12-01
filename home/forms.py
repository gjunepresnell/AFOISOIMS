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
  contact_number = forms.CharField(label='Contac Number', widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius-md',}), required=True)
  dob = forms.DateField(label='Date of Birth', widget=forms.widgets.DateInput(attrs={'class': 'form-control form-control-sm border border-radius-md', 'type': 'date'}), required=True)
  pob_region = forms.ModelChoiceField(queryset=Region.objects.all(), label="Region (Place of Birth)", widget=autocomplete.ModelSelect2(url='region-autocomplete', attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  pob_province = forms.ModelChoiceField(queryset=Province.objects.all(), label="Province (Place of Birth)", widget=autocomplete.ModelSelect2(url='pob_province-autocomplete', forward=['pob_region'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  pob_municipality = forms.ModelChoiceField(queryset=Municipality.objects.all(), label="Municipality (Place of Birth)", widget=autocomplete.ModelSelect2(url='pob_municipality-autocomplete', forward=['pob_province'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  pob_barangay = forms.ModelChoiceField(queryset=Barangay.objects.all(), label="Barangay (Place of Birth)", widget=autocomplete.ModelSelect2(url='pob_barangay-autocomplete', forward=['pob_municipality'], attrs={'class':'form-control form-control-sm border border-radius-md select2', 'style': 'width:100%;', }), required=True)
  pob_address = forms.CharField(label='House Nr, Street (Place of Birth)', max_length=255, widget=forms.TextInput(attrs={'class': 'form-control form-control-sm border border-radius',}), required=False)
  
  class Meta:
    model = Profile
    fields = ['middle_name', 'ext_name', 'afpsn', 'rank', 'fos', 'bos', 'status', 'contact_number', 'dob', 'pob_region', 'pob_province', 'pob_municipality', 'pob_barangay', 'pob_address', 'picture', ]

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