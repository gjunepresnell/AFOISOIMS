from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy, reverse
from django.http import HttpResponse
from .forms import *
from .functions import *
from .decorators import *
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib import messages
from ajax_datatable.views import AjaxDatatableView
from bootstrap_modal_forms.generic import (
  BSModalCreateView,
  BSModalUpdateView,
  BSModalDeleteView
)
from django.core.mail import send_mail
from django.conf import settings
import socket
from rest_framework import generics
from .serializers import UsersSerializer
from django.contrib.auth.models import User
from two_factor.views.core import LoginView as BaseLoginView
from dal import autocomplete
from ph_geography.models import *

# Create your views here.

def is_ajax(meta):
  if 'HTTP_X_REQUESTED_WITH' not in meta:
    return False
  if meta['HTTP_X_REQUESTED_WITH'] == 'XMLHttpRequest':
    return True
  return False

class UsersViewSet(generics.ListCreateAPIView):
    # define queryset
    queryset = User.objects.all()

    # specify serializer to be used
    serializer_class = UsersSerializer
    
class UserLoginView(BaseLoginView):
  template_name = 'pages/sign-in.html'
  
  def get_context_data(self, **kwargs):
    ctx = super(UserLoginView, self).get_context_data(**kwargs)
    ctx['title'] = 'Login'
    ctx['options'] = get_settings()
    return ctx

def user_logout_view(request):
  logout(request)
  return redirect('login')

# User Management
@login_required(login_url='login')
def index(request):
  return redirect('home')

@login_required(login_url='login')
def home(request):
  template = 'pages/index.html'
  context = {
    'segment' : 'Home',
    'options': get_settings(),
  }
  return render(request, template, context)

def send_mail_page(request):
  context = {}
  try:
    print(socket.getaddrinfo('google.com', 443))
  except socket.gaierror as e:
    print('An error occurred: ', e)
  if request.method == 'POST':
    address = request.POST.get('address')
    subject = request.POST.get('subject')
    message = request.POST.get('message')

    if address and subject and message:
      try:
        send_mail(subject, message, settings.EMAIL_HOST_USER, [address])
        context['result'] = 'Email sent successfully'
      except Exception as e:
        context['result'] = f'Error sending email: {e}'
    else:
      context['result'] = 'All fields are required'
  
  return render(request, "pages/email.html", context)

@login_required(login_url='login')
def personnel_view(request):
  template = 'layouts/table.html'
  context = {
    'segment' : 'Personnel',
    'uri' : 'personnel',
    'modal_size' : 'xl',
    'options': get_settings(),
  }
  return render(request, template, context)

class PersonnelAjaxDatatableView(AjaxDatatableView):
  model = User
  title = 'Personnel'
  
  initial_order = [["id", "asc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'picture', 'title': 'Pic', 'searchable': False, 'orderable': False, 'visible': True, 'className': 'text-center', },
    {'name': 'rank', 'title': 'Rank', 'foreign_field': 'profile__rank__rank',  'visible': True, 'className': 'text-center', },
    {'name': 'first_name', 'title': 'First Name',  'visible': True, 'className': 'text-center', },
    {'name': 'last_name', 'title': 'Last Name',  'visible': True, 'className': 'text-center', },
    {'name': 'afpsn', 'title': 'AFPSN', 'foreign_field': 'profile__afpsn',  'visible': True, 'className': 'text-center', },
    {'name': 'fos', 'title': 'FOS/MOS', 'foreign_field': 'profile__fos__fos',  'visible': True, 'className': 'text-center', },
    {'name': 'bos', 'title': 'BOS', 'foreign_field': 'profile__bos__bos',  'visible': True, 'className': 'text-center', },
    {'name': 'dob', 'title': 'DOB', 'foreign_field': 'profile__dob',  'visible': True, 'className': 'text-center', },
    {'name': 'age', 'title': 'Age',  'visible': True, 'className': 'text-center', },
    {'name': 'doret', 'title': 'DORET',  'visible': True, 'className': 'text-center', },
    {'name': 'is_active', 'title': 'Active', 'searchable': False, 'orderable': True,  'visible': True, 'className': 'text-center', },
    {'name': 'tools', 'title': 'Tools', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', },
  ]
  
  def customize_row(self, row, obj):
    row['picture'] = f'<a href="{ obj.profile.picture.url }" target="_blank"><img class="img-fluid img-circle" width="50" src="{ obj.profile.picture.url }" alt="User profile picture"></a>'
    row['dob'] = obj.profile.dob
    row['age'] = obj.profile.age
    row['doret'] = obj.profile.doret
    edit_url = reverse('update-personnel', kwargs={'uuid': obj.profile.uuid })
    # change_password_url = reverse('change-password-user', kwargs={'uuid': obj.uuid })
    # delete_url = reverse('delete-user', kwargs={'pk': obj.user.id })
    row['tools'] = (
      f'<div class="dropdown">'
      f'<button class="btn dropdown-toggle" type="button" data-bs-toggle="dropdown" aria-expanded="false">'
      f'<i class="fas fa-sliders-h"></i></button>'
      f'<ul class="dropdown-menu dropdown-menu-end">'
      f'<li><a class="dropdown-item bs-modal update-data2" href="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a></li>'
      f'<li><a class="dropdown-item bs-modal change-password-data" href="#" data-form-url="#"><i class="fas fa-key"></i> Change Password</a></li>'
      f'<li><hr class="dropdown-divider border-secondary"></li>'
      f'<li><a class="dropdown-item text-danger bs-modal delete-data" href="#" data-form-url="#"><i class="fas fa-trash"></i> Delete</a></li>'
      f'</ul></div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    qs = qs.filter(is_active=True, profile__role__role__in=['Personnel'])  
    return qs

@login_required(login_url='login')
@allowed_users(allowed_roles=['System Administrator'])
def create_personnel(request):
  template = 'pages/personnel/form-data-create.html'
  form = CreatePersonnelForm()
  profileForm = PersonnelForm()
  
  if request.method == 'POST':
    form = CreatePersonnelForm(request.POST)
    profileForm = PersonnelForm(request.POST, request.FILES)
    if form.is_valid() and profileForm.is_valid():
      if not is_ajax(request.META):
        user = form.save()
        user.username = generate_unique_username(user.first_name, user.last_name)
        user.set_password(generate_random_password())
        user.save()
        
        profile = Profile.objects.get(user=int(user.id))
        profileForm = PersonnelForm(request.POST, request.FILES, instance=profile)
        p = profileForm.save(commit=False)
        p.user_id = user.id
        p.is_active = True
        p.role = Role.objects.get(role='Personnel')
        p.save()
      messages.success(request, 'Personnel details was successfully added!')
      return redirect('personnel')
    else:
      messages.error(request, 'Please correct the error.')
  context = {
    'options': get_settings(),
    'form' : form,
    'profileForm' : profileForm,
    'segment' : 'Personnel',
    'mode' : 'Create',    
  }
  return render(request, template, context)

@login_required(login_url='login')
def personnel_primary(request, uuid):
  template = 'pages/personnel/primary.html'
  user = get_object_or_404(User, profile__uuid=uuid)
  userForm = PersonnelUserForm(instance=user)
  profile = Profile.objects.get(user=int(user.id))
  profileForm = ProfilePrimaryForm(instance=profile)
  
  if request.method == 'POST':
    userForm = PersonnelUserForm(request.POST, instance=user)
    profileForm = ProfilePrimaryForm(request.POST, request.FILES, instance=profile)
    if userForm.is_valid() and profileForm.is_valid():
      if not is_ajax(request.META):
        userForm.save()
        profileForm.save()
      messages.success(request, 'Personnel details was successfully updated!')
      return redirect('personnel')
    else:
      messages.error(request, 'Please correct the error.')
  context = {
    'options': get_settings(),
    'userForm' : userForm,
    'profileForm' : profileForm,
    'profile' : profile,
    'segment' : 'Personnel',
    'active_nav' : 'primary',
    'mode' : 'Update',
  }
  return render(request, template, context)

@login_required(login_url='login')
def professional_view(request, uuid):
  template = 'pages/personnel/professional.html'
  user = get_object_or_404(User, profile__uuid=uuid)
  profile = Profile.objects.get(user=int(user.id))
  context = {
    'segment' : 'Personnel',
    'uri' : 'personnel',
    'modal_size' : 'sm',
    'active_nav' : 'professional',
    'options': get_settings(),
    'profile' : profile,
  }
  return render(request, template, context)

class APEAjaxDatatableView(AjaxDatatableView):
  model = APE
  title = 'APE'
  
  initial_order = [["date", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'date', 'title': 'Date taken',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'profile', 'title': 'Profile', 'foreign_field': 'profile__profile',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': 'Tools', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-ape', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-ape', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-ape btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-ape btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class APECreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = APEForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'APE details was successfully created.')
    return redirect('personnel-professional', uuid=uuid)
  
  def get_context_data(self, **kwargs):
    ctx = super(APECreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'APE'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'ape'
    ctx['options'] = get_settings()
    return ctx

class APEUpdateView(BSModalUpdateView):
  model = APE
  template_name = 'pages/personnel/form-data.html'
  form_class = APEForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'APE details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid)
  
  def get_context_data(self, **kwargs):
    ctx = super(APEUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'APE'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'ape'
    ctx['options'] = get_settings()
    return ctx
  
class APEDeleteView(BSModalDeleteView):
  model = APE
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'APE was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid})
  
  def get_context_data(self, **kwargs):
    ctx = super(APEDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'APE'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'ape'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.date} ({self.object.profile})'
    return ctx

class PFTAjaxDatatableView(AjaxDatatableView):
  model = PFT
  title = 'PFT'
  
  initial_order = [["date", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'purpose', 'title': 'Purpose', 'foreign_field': 'purpose__purpose',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date', 'title': 'Date taken',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'remarks', 'title': 'Remarks', 'foreign_field': 'remarks__remarks',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': 'Tools', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-pft', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-pft', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-pft btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-pft btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class PFTCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = PFTForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'PFT details was successfully created.')
    return redirect('personnel-professional', uuid=uuid)
  
  def get_context_data(self, **kwargs):
    ctx = super(PFTCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'PFT'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'pft'
    ctx['options'] = get_settings()
    return ctx

class PFTUpdateView(BSModalUpdateView):
  model = PFT
  template_name = 'pages/personnel/form-data.html'
  form_class = PFTForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'PFT details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid)
  
  def get_context_data(self, **kwargs):
    ctx = super(PFTUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'PFT'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'pft'
    ctx['options'] = get_settings()
    return ctx
  
class PFTDeleteView(BSModalDeleteView):
  model = PFT
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'PFT was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid})
  
  def get_context_data(self, **kwargs):
    ctx = super(PFTDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'PFT'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'pft'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.date} ({self.object.profile})'
    return ctx

class RegionAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Region.objects.none()
    qs = Region.objects.all()
    return qs

class POBProvinceAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Province.objects.none()
    pob_region = self.forwarded.get('pob_region', None)
    qs = Region.objects.filter(id=pob_region).all() if pob_region else Province.objects.none()
    return qs

class POBProvinceAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Province.objects.none()
    pob_region = self.forwarded.get('pob_region', None)
    qs = Province.objects.filter(region_id=int(pob_region)).all() if pob_region else Province.objects.none()
    return qs

class POBMunicipalityAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Municipality.objects.none()
    pob_province = self.forwarded.get('pob_province', None)
    qs = Municipality.objects.filter(province_id=int(pob_province)).all() if pob_province else Municipality.objects.none()
    return qs

class POBBarangayAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Barangay.objects.none()
    pob_municipality = self.forwarded.get('pob_municipality', None)
    qs = Barangay.objects.filter(municipality_id=int(pob_municipality)).all() if pob_municipality else Barangay.objects.none()
    return qs

# User Management
@login_required(login_url='login')
@allowed_users(allowed_roles=['System Administrator'])
def users_view(request):
  template = 'pages/users/table.html'
  user = User.objects.all()
  context = {
    'segment' : 'Users',
    'uri' : 'users',
    'modal_size' : 'xl',
    'options': get_settings(),
    'users': user,
  }
  return render(request, template, context)

class UserAjaxDatatableView(AjaxDatatableView):
  model = Profile
  title = 'Users'
  
  initial_order = [["id", "asc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'picture', 'title': 'Pic', 'searchable': False, 'orderable': False, 'visible': True, 'className': 'text-center', },
    {'name': 'username', 'title': 'Username', 'foreign_field': 'user__username',  'visible': True, 'className': 'text-center', },
    {'name': 'first_name', 'title': 'First Name', 'foreign_field': 'user__first_name',  'visible': True, 'className': 'text-center', },
    {'name': 'last_name', 'title': 'Last Name', 'foreign_field': 'user__last_name',  'visible': True, 'className': 'text-center', },
    {'name': 'email', 'title': 'Email', 'foreign_field': 'user__email',  'visible': True, 'className': 'text-center', },
    {'name': 'office', 'title': 'Office',  'visible': True, 'className': 'text-center', },
    {'name': 'role', 'title': 'Role', 'foreign_field': 'role__role', 'searchable': True, 'orderable': True,  'visible': True, 'className': 'text-center', },
    {'name': 'is_active', 'title': 'Active', 'foreign_field': 'user__is_active', 'searchable': False, 'orderable': True,  'visible': True, 'className': 'text-center', },
    {'name': 'tools', 'title': 'Tools', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', },
  ]
  
  def customize_row(self, row, obj):
    row['picture'] = f'<a href="{ obj.picture.url }" target="_blank"><img class="img-fluid img-circle" width="50" src="{ obj.picture.url }" alt="User profile picture"></a>'
    row['is_active'] = '<span class="badge rounded-pill bg-success">Active</span>' if row['is_active'] else '<span class="badge rounded-pill bg-secondary">Inactive</span>'
    edit_url = reverse('update-user', kwargs={'uuid': obj.uuid })
    change_password_url = reverse('change-password-user', kwargs={'uuid': obj.uuid })
    delete_url = reverse('delete-user', kwargs={'pk': obj.user.id })
    row['tools'] = (
      f'<div class="dropdown">'
      f'<button class="btn dropdown-toggle" type="button" data-bs-toggle="dropdown" aria-expanded="false">'
      f'<i class="fas fa-sliders-h"></i></button>'
      f'<ul class="dropdown-menu dropdown-menu-end">'
      f'<li><a class="dropdown-item bs-modal update-data" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a></li>'
      f'<li><a class="dropdown-item bs-modal change-password-data" href="#" data-form-url="{change_password_url}"><i class="fas fa-key"></i> Change Password</a></li>'
      f'<li><hr class="dropdown-divider border-secondary"></li>'
      f'<li><a class="dropdown-item text-danger bs-modal delete-data" href="#" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</a></li>'
      f'</ul></div>'
    )
    return

@login_required(login_url='login')
@allowed_users(allowed_roles=['System Administrator'])
def create_user(request):
  template = 'pages/users/form-data.html'
  form = CreateUserForm()
  profileForm = ProfileForm()
  
  if request.method == 'POST':
    form = CreateUserForm(request.POST)
    profileForm = ProfileForm(request.POST, request.FILES)
    if form.is_valid() and profileForm.is_valid():
      if not is_ajax(request.META):
        user = form.save()
        
        profile = Profile.objects.get(user=int(user.id))
        profileForm = ProfileForm(request.POST, request.FILES, instance=profile)
        p = profileForm.save(commit=False)
        p.user_id = user.id
        p.save()
      messages.success(request, 'User details was successfully added!')
      return redirect('users')
    else:
      messages.error(request, 'Please correct the error.')
  context = {
    'options': get_settings(),
    'form' : form,
    'profileForm' : profileForm,
    'segment' : 'User',
    'mode' : 'Create',    
  }
  return render(request, template, context)

@login_required(login_url='login')
@allowed_users(allowed_roles=['System Administrator'])
def update_user(request, uuid):
  template = 'pages/users/form-data.html'
  user = get_object_or_404(User, profile__uuid=uuid)
  form = UpdateUserForm(instance=user)
  profile = Profile.objects.get(user=int(user.id))
  profileForm = ProfileForm(instance=profile)
  
  if request.method == 'POST':
    form = UpdateUserForm(request.POST, instance=user)
    profileForm = ProfileForm(request.POST, request.FILES, instance=profile)
    if form.is_valid() and profileForm.is_valid():
      if not is_ajax(request.META):
        form.save()
        profileForm.save()
      messages.success(request, 'User details was successfully updated!')
      return redirect('users')
    else:
      messages.error(request, 'Please correct the error.')
  context = {
    'options': get_settings(),
    'form' : form,
    'profileForm' : profileForm,
    'segment' : 'User',
    'mode' : 'Update',
  }
  return render(request, template, context)

@login_required(login_url='login')
@allowed_users(allowed_roles=['System Administrator'])
def change_password_user(request, uuid):
  template = 'pages/users/change-password.html' 
  user = get_object_or_404(User, profile__uuid=uuid)
  form = SetPasswordForm(user=user)
  if request.method == 'POST':
    form = SetPasswordForm(user=user, data=request.POST)
    if form.is_valid():
      if not is_ajax(request.META):
        form.save()
      messages.success(request, 'Password successfully updated!')
      return redirect('users')
    else:
      messages.error(request, 'Please correct the error below.')
  context = {
    'options': get_settings(),
    'form' : form,
    'segment' : 'User',
    'mode' : 'Change Password',    
  }
  return render(request, template, context)

class UserDeleteView(BSModalDeleteView):
  model = User
  template_name = 'layouts/form-data-delete.html'
  success_message = 'User was successfully deleted.'
  success_url = reverse_lazy('users')
  
  def get_context_data(self, **kwargs):
    ctx = super(UserDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'User'
    ctx['mode'] = 'Delete'
    ctx['options'] = get_settings()
    ctx['object_name'] = self.object.profile
    return ctx

# Rank Management
@login_required(login_url='login')
@allowed_users(allowed_roles=['System Administrator'])
def ranks_view(request):
  template = 'layouts/table.html'
  context = {
    'segment' : 'Ranks',
    'uri' : 'ranks',
    'modal_size' : 'sm',
    'options': get_settings(),
  }
  return render(request, template, context)

class RankAjaxDatatableView(AjaxDatatableView):
  model = Rank
  title = 'Ranks'
  
  initial_order = [["id", "asc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'rank', 'visible': True, },
    {'name': 'rank_full', 'visible': True, },
    {'name': 'grade', 'visible': True, 'className': 'text-center', },
    {'name': 'type', 'visible': True, 'className': 'text-center', },
    {'name': 'tools', 'title': 'Tools', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', },
  ]
  
  def customize_row(self, row, obj):
    row['tools'] = '<div class="btn-group"><button type="button" class="update-data btn btn-sm btn-outline-primary mb-0" data-form-url="update/%s/"><i class="fas fa-pencil-alt"></i> Edit</button><button type="button" class="delete-data btn btn-sm btn-danger mb-0" data-form-url="delete/%s/"><i class="fas fa-trash"></i> Delete</button></div>' % (row['pk'], row['pk'])
    if(row['type'] in ['Officer', 'EP']):
      row['grade'] = f"{row['type'][0]}-{row['grade']}"
    return
  
class RankCreateView(BSModalCreateView):
  template_name = 'layouts/form-data.html'
  form_class = RankModelForm
  success_message = 'Rank was successfully created.'
  success_url = reverse_lazy('ranks')
  
  def get_context_data(self, **kwargs):
    ctx = super(RankCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Rank'
    ctx['mode'] = 'Create'
    ctx['options'] = get_settings()
    return ctx

class RankUpdateView(BSModalUpdateView):
  model = Rank
  template_name = 'layouts/form-data.html'
  form_class = RankModelForm
  success_message = 'Rank was successfully updated.'
  success_url = reverse_lazy('ranks')
  
  def get_context_data(self, **kwargs):
    ctx = super(RankUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Rank'
    ctx['mode'] = 'Update'
    ctx['options'] = get_settings()
    return ctx
  
class RankDeleteView(BSModalDeleteView):
  model = Rank
  template_name = 'layouts/form-data-delete.html'
  success_message = 'Rank was successfully deleted.'
  success_url = reverse_lazy('ranks')
  
  def get_context_data(self, **kwargs):
    ctx = super(RankDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Rank'
    ctx['mode'] = 'Delete'
    ctx['options'] = get_settings()
    ctx['object_name'] = self.object.rank
    return ctx