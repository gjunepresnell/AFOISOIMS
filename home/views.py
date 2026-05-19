import html
import logging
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
from django.template.loader import get_template, render_to_string
from xhtml2pdf import pisa
from weasyprint import HTML
import tempfile
from io import BytesIO
import io
import re
import barcode
from barcode.writer import SVGWriter

logger = logging.getLogger(__name__)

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
    soi_url = reverse('generate-soi', kwargs={'uuid': obj.profile.uuid })
    # delete_url = reverse('delete-user', kwargs={'pk': obj.user.id })
    row['tools'] = (
      f'<div class="dropdown">'
      f'<button class="btn dropdown-toggle" type="button" data-bs-toggle="dropdown" aria-expanded="false">'
      f'<i class="fas fa-sliders-h"></i></button>'
      f'<ul class="dropdown-menu dropdown-menu-end">'
      f'<li><a class="dropdown-item bs-modal update-data2" href="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a></li>'
      f'<li><a class="dropdown-item bs-modal" href="{soi_url}" target="_blank"><i class="fas fa-file"></i> Generate SOI</a></li>'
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
      return redirect('update-personnel', uuid=uuid )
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
def professional_view(request, uuid, tab='ape'):
  template = 'pages/personnel/professional.html'
  user = get_object_or_404(User, profile__uuid=uuid)
  profile = Profile.objects.get(user=int(user.id))
  context = {
    'segment' : 'Personnel',
    'uri' : 'personnel',
    'modal_size' : 'md',
    'active_nav' : 'professional',
    'tab' : tab,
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
    return redirect('personnel-professional', uuid=uuid, tab='ape')
  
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
    return redirect('personnel-professional', uuid=uuid, tab='ape')
  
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
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'ape'})
  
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
    return redirect('personnel-professional', uuid=uuid, tab='pft')
  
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
    return redirect('personnel-professional', uuid=uuid, tab='pft')
  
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
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'pft'})
  
  def get_context_data(self, **kwargs):
    ctx = super(PFTDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'PFT'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'pft'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.date} ({self.object.purpose})'
    return ctx

class DutyAssignmentAjaxDatatableView(AjaxDatatableView):
  model = DutyAssignment
  title = 'Duty Assignment'
  
  initial_order = [["date_start", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'designation', 'title': 'Designation', 'foreign_field': 'designation__designation',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'unit', 'title': 'Unit', 'foreign_field': 'unit__office',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_start', 'title': 'Date start',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-duty" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-duty', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-duty', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-duty btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-duty btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class DutyAssignmentCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = DutyAssignmentForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Duty assignment details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='assignment')
  
  def get_context_data(self, **kwargs):
    ctx = super(DutyAssignmentCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Duty Assignment'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'duty'
    ctx['options'] = get_settings()
    return ctx

class DutyAssignmentUpdateView(BSModalUpdateView):
  model = DutyAssignment
  template_name = 'pages/personnel/form-data.html'
  form_class = DutyAssignmentForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Duty assignment details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='assignment')
  
  def get_context_data(self, **kwargs):
    ctx = super(DutyAssignmentUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Duty Assignment'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'duty'
    ctx['options'] = get_settings()
    return ctx
  
class DutyAssignmentDeleteView(BSModalDeleteView):
  model = DutyAssignment
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Duty assignment was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'assignment'})
  
  def get_context_data(self, **kwargs):
    ctx = super(DutyAssignmentDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Duty Assignment'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'duty'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.designation} - {self.object.unit}  ({self.object.date_start})'
    return ctx

class AdditionalDutyAjaxDatatableView(AjaxDatatableView):
  model = AdditionalDuty
  title = 'Additional Duty'
  
  initial_order = [["date_start", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'designation', 'title': 'Designation', 'foreign_field': 'designation__designation',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'unit', 'title': 'Unit', 'foreign_field': 'unit__office',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_start', 'title': 'Date start',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_end', 'title': 'Date end',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-additional" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-additional', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-additional', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-additional btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-additional btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class AdditionalDutyCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = AdditionalDutyForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Additional duty details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='assignment')
  
  def get_context_data(self, **kwargs):
    ctx = super(AdditionalDutyCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Additional Duty'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'additional'
    ctx['options'] = get_settings()
    return ctx

class AdditionalDutyUpdateView(BSModalUpdateView):
  model = AdditionalDuty
  template_name = 'pages/personnel/form-data.html'
  form_class = AdditionalDutyForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Additional duty details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='assignment')
  
  def get_context_data(self, **kwargs):
    ctx = super(AdditionalDutyUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Additional Duty'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'additional'
    ctx['options'] = get_settings()
    return ctx
  
class AdditionalDutyDeleteView(BSModalDeleteView):
  model = AdditionalDuty
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Additional duty was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'assignment'})
  
  def get_context_data(self, **kwargs):
    ctx = super(AdditionalDutyDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Additional Duty'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'additional'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.designation} - {self.object.unit}  ({self.object.date_start})'
    return ctx

class SpecialDutyAjaxDatatableView(AjaxDatatableView):
  model = SpecialDuty
  title = 'Special Duty'
  
  initial_order = [["date_start", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'designation', 'title': 'Designation', 'foreign_field': 'designation__designation',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'unit', 'title': 'Unit', 'foreign_field': 'unit__office',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_start', 'title': 'Date start',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_end', 'title': 'Date end',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-special" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-special', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-special', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-special btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-special btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class SpecialDutyCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = SpecialDutyForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Special duty details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='assignment')
  
  def get_context_data(self, **kwargs):
    ctx = super(SpecialDutyCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Special Duty'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'special'
    ctx['options'] = get_settings()
    return ctx

class SpecialDutyUpdateView(BSModalUpdateView):
  model = SpecialDuty
  template_name = 'pages/personnel/form-data.html'
  form_class = SpecialDutyForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Special duty details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='assignment')
  
  def get_context_data(self, **kwargs):
    ctx = super(SpecialDutyUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Special Duty'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'special'
    ctx['options'] = get_settings()
    return ctx
  
class SpecialDutyDeleteView(BSModalDeleteView):
  model = SpecialDuty
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Special duty was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'assignment'})
  
  def get_context_data(self, **kwargs):
    ctx = super(SpecialDutyDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Special Duty'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'special'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.designation} - {self.object.unit}  ({self.object.date_start})'
    return ctx

class PreviousAssignmentAjaxDatatableView(AjaxDatatableView):
  model = AssignmentHistory
  title = 'Previous Assignment'
  
  initial_order = [["date_start", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'designation', 'title': 'Designation', 'foreign_field': 'designation__designation',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'unit', 'title': 'Unit', 'foreign_field': 'unit__office',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_start', 'title': 'Date start',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-previous" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-previous', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-previous', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-previous btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-previous btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class PreviousAssignmentCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = PreviousAssignmentForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Previous assignment details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='assignment')
  
  def get_context_data(self, **kwargs):
    ctx = super(PreviousAssignmentCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Previous Assignment'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'previous'
    ctx['options'] = get_settings()
    return ctx

class PreviousAssignmentUpdateView(BSModalUpdateView):
  model = AssignmentHistory
  template_name = 'pages/personnel/form-data.html'
  form_class = PreviousAssignmentForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Previous assignment details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='assignment')
  
  def get_context_data(self, **kwargs):
    ctx = super(PreviousAssignmentUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Previous Assignment'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'previous'
    ctx['options'] = get_settings()
    return ctx
  
class PreviousAssignmentDeleteView(BSModalDeleteView):
  model = AssignmentHistory
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Previous assignment was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'assignment'})
  
  def get_context_data(self, **kwargs):
    ctx = super(PreviousAssignmentDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Previous Assignment'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'previous'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.designation} - {self.object.unit}  ({self.object.date_start})'
    return ctx

class CivilianEducationAjaxDatatableView(AjaxDatatableView):
  model = CivilianEducation
  title = 'Civilian Education'
  
  initial_order = [["date_completed", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'course', 'title': 'Course taken', 'foreign_field': 'course__course',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'school_name', 'title': 'Name of School',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_completed', 'title': 'Date completed',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'rating', 'title': 'Rating',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'ranking', 'title': 'Ranking',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-civilianeducation" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-civilianeducation', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-civilianeducation', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-civilianeducation btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-civilianeducation btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class CivilianEducationCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = CivilianEducationForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Educational attainment details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='civilianschooling')
  
  def get_context_data(self, **kwargs):
    ctx = super(CivilianEducationCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Educational Attainment'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'civilianeducation'
    ctx['options'] = get_settings()
    return ctx

class CivilianEducationUpdateView(BSModalUpdateView):
  model = CivilianEducation
  template_name = 'pages/personnel/form-data.html'
  form_class = CivilianEducationForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Educational attainment details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='civilianschooling')
  
  def get_context_data(self, **kwargs):
    ctx = super(CivilianEducationUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Educational Attainment'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'civilianeducation'
    ctx['options'] = get_settings()
    return ctx
  
class CivilianEducationDeleteView(BSModalDeleteView):
  model = CivilianEducation
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Educational attainment was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'civilianschooling'})
  
  def get_context_data(self, **kwargs):
    ctx = super(CivilianEducationDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Educational Attainment'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'civilianeducation'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.course} ({self.object.school_name})'
    return ctx

class CivilianTrainingAjaxDatatableView(AjaxDatatableView):
  model = CivilianTraining
  title = 'Civilian Training'
  
  initial_order = [["date_completed", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'course', 'title': 'Course taken', 'foreign_field': 'course__course',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'school_name', 'title': 'Name of School',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_completed', 'title': 'Date completed',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'rating', 'title': 'Rating',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'ranking', 'title': 'Ranking',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-civiliantraining" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-civiliantraining', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-civiliantraining', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-civiliantraining btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-civiliantraining btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class CivilianTrainingCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = CivilianTrainingForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Civilian training details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='civilianschooling')
  
  def get_context_data(self, **kwargs):
    ctx = super(CivilianTrainingCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Civilian Training'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'civiliantraining'
    ctx['options'] = get_settings()
    return ctx

class CivilianTrainingUpdateView(BSModalUpdateView):
  model = CivilianTraining
  template_name = 'pages/personnel/form-data.html'
  form_class = CivilianTrainingForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Civilian training details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='civilianschooling')
  
  def get_context_data(self, **kwargs):
    ctx = super(CivilianTrainingUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Civilian Training'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'civiliantraining'
    ctx['options'] = get_settings()
    return ctx
  
class CivilianTrainingDeleteView(BSModalDeleteView):
  model = CivilianTraining
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Civilian training was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'civilianschooling'})
  
  def get_context_data(self, **kwargs):
    ctx = super(CivilianTrainingDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Civilian Training'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'civiliantraining'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.course} ({self.object.school_name})'
    return ctx

class CareerCourseAjaxDatatableView(AjaxDatatableView):
  model = CareerCourse
  title = 'Career Course'
  
  initial_order = [["date_completed", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'course', 'title': 'Course taken', 'foreign_field': 'course__course',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'school_name', 'title': 'Name of School',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_completed', 'title': 'Date completed',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-careercourse" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-careercourse', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-careercourse', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-careercourse btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-careercourse btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class CareerCourseCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = CareerCourseForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Career course details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='militaryschooling')
  
  def get_context_data(self, **kwargs):
    ctx = super(CareerCourseCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Career Course'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'careercourse'
    ctx['options'] = get_settings()
    return ctx

class CareerCourseUpdateView(BSModalUpdateView):
  model = CareerCourse
  template_name = 'pages/personnel/form-data.html'
  form_class = CareerCourseForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Career course details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='militaryschooling')
  
  def get_context_data(self, **kwargs):
    ctx = super(CareerCourseUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Career Course'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'careercourse'
    ctx['options'] = get_settings()
    return ctx
  
class CareerCourseDeleteView(BSModalDeleteView):
  model = CareerCourse
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Career course was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'militaryschooling'})
  
  def get_context_data(self, **kwargs):
    ctx = super(CareerCourseDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Career Course'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'careercourse'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.course} ({self.object.school_name})'
    return ctx

class NonCareerCourseAjaxDatatableView(AjaxDatatableView):
  model = NonCareerCourse
  title = 'Non-Career Course'
  
  initial_order = [["date_completed", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'course', 'title': 'Course taken', 'foreign_field': 'course__course',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'school_name', 'title': 'Name of School',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_completed', 'title': 'Date completed',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-noncareercourse" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-noncareercourse', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-noncareercourse', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-noncareercourse btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-noncareercourse btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class NonCareerCourseCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = NonCareerCourseForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Non-Career course details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='militaryschooling')
  
  def get_context_data(self, **kwargs):
    ctx = super(NonCareerCourseCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Non-Career Course'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'noncareercourse'
    ctx['options'] = get_settings()
    return ctx

class NonCareerCourseUpdateView(BSModalUpdateView):
  model = NonCareerCourse
  template_name = 'pages/personnel/form-data.html'
  form_class = NonCareerCourseForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Non-Career course details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='militaryschooling')
  
  def get_context_data(self, **kwargs):
    ctx = super(NonCareerCourseUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Non-Career Course'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'noncareercourse'
    ctx['options'] = get_settings()
    return ctx
  
class NonCareerCourseDeleteView(BSModalDeleteView):
  model = NonCareerCourse
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Non-Career course was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'militaryschooling'})
  
  def get_context_data(self, **kwargs):
    ctx = super(NonCareerCourseDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Non-Career Course'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'noncareercourse'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.course} ({self.object.school_name})'
    return ctx

class AwardAjaxDatatableView(AjaxDatatableView):
  model = Award
  title = 'Awards'
  
  initial_order = [["date_received", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'date_received', 'title': 'Date received',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'type', 'title': 'Type of Award', 'foreign_field': 'type__type',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'achievement', 'title': 'Achievement',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'authority', 'title': 'Authority',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-award" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-award', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-award', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-award btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-award btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class AwardCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = AwardForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Award details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='award')
  
  def get_context_data(self, **kwargs):
    ctx = super(AwardCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Award'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'award'
    ctx['options'] = get_settings()
    return ctx

class AwardUpdateView(BSModalUpdateView):
  model = Award
  template_name = 'pages/personnel/form-data.html'
  form_class = AwardForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Award details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='award')
  
  def get_context_data(self, **kwargs):
    ctx = super(AwardUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Award'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'award'
    ctx['options'] = get_settings()
    return ctx
  
class AwardDeleteView(BSModalDeleteView):
  model = Award
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Award was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'award'})
  
  def get_context_data(self, **kwargs):
    ctx = super(AwardDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Award'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'award'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'({self.object.date_received}) - {self.object.type}'
    return ctx

class MilitaryAwardAjaxDatatableView(AjaxDatatableView):
  model = MilitaryAward
  title = 'Military Awards'
  
  initial_order = [["date_received", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'date_received', 'title': 'Date received',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'type', 'title': 'Type of Award', 'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'achievement', 'title': 'Achievement',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'authority', 'title': 'Authority',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-militaryaward" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-militaryaward', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-militaryaward', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-militaryaward btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-militaryaward btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class MilitaryAwardCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = MilitaryAwardForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Military award details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='award')
  
  def get_context_data(self, **kwargs):
    ctx = super(MilitaryAwardCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Military Award'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'militaryaward'
    ctx['options'] = get_settings()
    return ctx

class MilitaryAwardUpdateView(BSModalUpdateView):
  model = MilitaryAward
  template_name = 'pages/personnel/form-data.html'
  form_class = MilitaryAwardForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Military award details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='award')
  
  def get_context_data(self, **kwargs):
    ctx = super(MilitaryAwardUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Military Award'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'militaryaward'
    ctx['options'] = get_settings()
    return ctx

class MilitaryAwardDeleteView(BSModalDeleteView):
  model = MilitaryAward
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Military Award was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'award'})
  
  def get_context_data(self, **kwargs):
    ctx = super(MilitaryAwardDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Military Award'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'militaryaward'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'({self.object.date_received}) - {self.object.type}'
    return ctx

class CivilianAwardAjaxDatatableView(AjaxDatatableView):
  model = CivilianAward
  title = 'Civilian Awards'
  
  initial_order = [["date_received", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'date_received', 'title': 'Date received',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'type', 'title': 'Type of Award', 'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'achievement', 'title': 'Achievement',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'authority', 'title': 'Authority',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-civilianaward" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-civilianaward', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-civilianaward', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-civilianaward btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-civilianaward btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class CivilianAwardCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = CivilianAwardForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Civilian award details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='award')
  
  def get_context_data(self, **kwargs):
    ctx = super(CivilianAwardCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Civilian Award'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'civilianaward'
    ctx['options'] = get_settings()
    return ctx

class CivilianAwardUpdateView(BSModalUpdateView):
  model = CivilianAward
  template_name = 'pages/personnel/form-data.html'
  form_class = CivilianAwardForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Civilian award details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='award')
  
  def get_context_data(self, **kwargs):
    ctx = super(CivilianAwardUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Civilian Award'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'civilianaward'
    ctx['options'] = get_settings()
    return ctx

class CivilianAwardDeleteView(BSModalDeleteView):
  model = CivilianAward
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Civilian Award was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'award'})
  
  def get_context_data(self, **kwargs):
    ctx = super(CivilianAwardDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Civilian Award'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'civilianaward'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'({self.object.date_received}) - {self.object.type}'
    return ctx

class StatementOfServiceAjaxDatatableView(AjaxDatatableView):
  model = StatementOfService
  title = 'Military Service'
  
  initial_order = [["date_start", "desc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'category', 'title': 'Category', 'foreign_field': 'category__category', 'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'rank', 'title': 'Rank', 'foreign_field': 'rank__rank', 'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'authority', 'title': 'Authority',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_start', 'title': 'Date start',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'date_end', 'title': 'Date end',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': '<button id="create-statementofservice" class="btn btn-sm btn-primary mb-0" type="button"><i class="material-symbols-rounded">add</i> Add New</button>', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    edit_url = reverse('update-personnel-professional-statementofservice', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-professional-statementofservice', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-statementofservice btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-statementofservice btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class StatementOfServiceCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = StatementOfServiceForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Military service details was successfully created.')
    return redirect('personnel-professional', uuid=uuid, tab='statementofservice')
  
  def get_context_data(self, **kwargs):
    ctx = super(StatementOfServiceCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Military Service'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'statementofservice'
    ctx['options'] = get_settings()
    return ctx

class StatementOfServiceUpdateView(BSModalUpdateView):
  model = StatementOfService
  template_name = 'pages/personnel/form-data.html'
  form_class = StatementOfServiceForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Military service details was successfully updated.')
    return redirect('personnel-professional', uuid=uuid, tab='statementofservice')
  
  def get_context_data(self, **kwargs):
    ctx = super(StatementOfServiceUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Military Service'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'statementofservice'
    ctx['options'] = get_settings()
    return ctx

class StatementOfServiceDeleteView(BSModalDeleteView):
  model = StatementOfService
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Military service was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-professional', kwargs={'uuid':uuid, 'tab':'statementofservice'})
  
  def get_context_data(self, **kwargs):
    ctx = super(StatementOfServiceDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Military Service'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'statementofservice'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.category} ({self.object.rank})'
    return ctx

@login_required(login_url='login')
def dependent_view(request, uuid):
  template = 'pages/personnel/dependent.html'
  user = get_object_or_404(User, profile__uuid=uuid)
  profile = Profile.objects.get(user=int(user.id))
  maritalForm = ProfileDependentForm(instance=profile)
  spouse = Spouse.objects.filter(user=user).first()
  spouseForm = SpouseForm(instance=spouse)
  emergency_person = EmergencyPerson.objects.filter(user=user).first()
  emergencyPersonForm = EmergencyPersonForm(instance=emergency_person)
  
  if request.method == 'POST':
    maritalForm = ProfileDependentForm(request.POST, instance=profile)
    spouseForm = SpouseForm(request.POST, instance=spouse)
    emergencyPersonForm = EmergencyPersonForm(request.POST, instance=emergency_person)
    
    if maritalForm.is_valid() and spouseForm.is_valid() and emergencyPersonForm.is_valid():
      if not is_ajax(request.META):
        maritalForm.save()
        spouseForm.save()
        emergencyPersonForm.save()
      messages.success(request, 'Dependents\' and beneficiaries\' details were successfully updated!')
      return redirect('personnel-dependent', uuid=uuid )
    else:
      messages.error(request, 'Please correct the error.')
  context = {
    'segment' : 'Personnel',
    'uri' : 'personnel',
    'modal_size' : 'md',
    'active_nav' : 'dependent',
    'options': get_settings(),
    'profile' : profile,
    'maritalForm' : maritalForm,
    'spouseForm' : spouseForm,
    'emergencyPersonForm' : emergencyPersonForm,
    'mode' : 'Update',
  }
  return render(request, template, context)

class DependentAjaxDatatableView(AjaxDatatableView):
  model = Dependent
  title = 'Dependent'
  
  initial_order = [["id", "asc"], ]
  length_menu = [[10, 20, 50, 100, -1], [10, 20, 50, 100, 'all']]
  search_values_separator = '+'

  column_defs = [
    {'name': 'id', 'visible': False, 'orderable': True},
    {'name': 'relationship', 'title': 'Relationship', 'foreign_field': 'relationship__relationship',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'name', 'title': 'Name',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'contact_number', 'title': 'Contact Number',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'dob', 'title': 'Date of Birth',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'address', 'title': 'Present Address',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'landbank', 'title': 'Bank Account (LBP)',  'visible': True, 'searchable': False, 'className': 'text-center', },
    {'name': 'tools', 'title': 'Tools', 'placeholder': True, 'searchable': False, 'orderable': False, 'className': 'text-center', 'width': 200, },
  ]
  
  def customize_row(self, row, obj):
    row['address'] = f'{obj.address}, {obj.barangay}, {obj.municipality}, {obj.province}'
    edit_url = reverse('update-personnel-dependent-dependent', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    delete_url = reverse('delete-personnel-dependent-dependent', kwargs={'uuid': obj.user.profile.uuid, 'pk': obj.id })
    row['tools'] = (
      f'<div class="btn-group">'
      f'<a type="button" class="update-dependent btn btn-sm btn-outline-primary mb-0" href="#" data-form-url="{edit_url}"><i class="fas fa-pencil-alt"></i> Edit</a>'
      f'<button type="button" class="delete-dependent btn btn-sm btn-danger mb-0" data-form-url="{delete_url}"><i class="fas fa-trash"></i> Delete</button>'
      f'</div>'
    )
    return
  
  def get_initial_queryset(self, request=None):
    qs = super().get_initial_queryset(request)
    uuid = self.kwargs.get('uuid')
    qs = qs.filter(user__profile__uuid=uuid)
    return qs

class DependentCreateView(BSModalCreateView):
  template_name = 'pages/personnel/form-data.html'
  form_class = DependentForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    user = get_object_or_404(User, profile__uuid=uuid)
    form.instance.user = user
    form.save()
    messages.success(self.request, 'Dependent details was successfully created.')
    return redirect('personnel-dependent', uuid=uuid)
  
  def get_context_data(self, **kwargs):
    ctx = super(DependentCreateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Dependent'
    ctx['mode'] = 'Create'
    ctx['form_name'] = 'dependent'
    ctx['options'] = get_settings()
    return ctx

class DependentUpdateView(BSModalUpdateView):
  model = Dependent
  template_name = 'pages/personnel/form-data.html'
  form_class = DependentForm
  
  def form_valid(self, form):
    uuid = self.kwargs.get('uuid')
    form.save()
    messages.success(self.request, 'Dependent details was successfully updated.')
    return redirect('personnel-dependent', uuid=uuid)
  
  def get_context_data(self, **kwargs):
    ctx = super(DependentUpdateView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Dependent'
    ctx['mode'] = 'Update'
    ctx['form_name'] = 'dependent'
    ctx['options'] = get_settings()
    return ctx
  
class DependentDeleteView(BSModalDeleteView):
  model = Dependent
  template_name = 'pages/personnel/form-data-delete.html'
  success_message = 'Dependent was successfully deleted.'
  
  def get_success_url(self):
    uuid = self.kwargs.get('uuid')
    return reverse('personnel-dependent', kwargs={'uuid':uuid})
  
  def get_context_data(self, **kwargs):
    ctx = super(DependentDeleteView, self).get_context_data(**kwargs)
    ctx['segment'] = 'Dependent'
    ctx['mode'] = 'Delete'
    ctx['form_name'] = 'dependent'
    ctx['options'] = get_settings()
    ctx['object_name'] = f'{self.object.name} ({self.object.relationship})'
    return ctx

@login_required(login_url='login')
def characteristics_view(request, uuid):
  template = 'pages/personnel/characteristics.html'
  user = get_object_or_404(User, profile__uuid=uuid)
  profile = Profile.objects.get(user=int(user.id))
  characteristic = Characteristic.objects.filter(user=user).first()
  characteristicForm = CharacteristicForm(instance=characteristic)
  
  if request.method == 'POST':
    characteristicForm = CharacteristicForm(request.POST, instance=characteristic)    
    if characteristicForm.is_valid():
      if not is_ajax(request.META):
        characteristicForm.save()
      messages.success(request, 'Personal details/characteristics were successfully updated!')
      return redirect('personnel-characteristics', uuid=uuid )
    else:
      messages.error(request, 'Please correct the error.')
  context = {
    'segment' : 'Personnel',
    'uri' : 'personnel',
    'modal_size' : 'md',
    'active_nav' : 'characteristics',
    'options': get_settings(),
    'profile' : profile,
    'characteristicForm' : characteristicForm,
    'mode' : 'Update',
  }
  return render(request, template, context)

class RegionAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Region.objects.none()
    qs = Region.objects.all()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class ProvinceAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Province.objects.none()
    region = self.forwarded.get('region', None)
    qs = Province.objects.filter(region_id=int(region)).all() if region else Province.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class MunicipalityAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Municipality.objects.none()
    province = self.forwarded.get('province', None)
    qs = Municipality.objects.filter(province_id=int(province)).all() if province else Municipality.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class BarangayAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Barangay.objects.none()
    municipality = self.forwarded.get('municipality', None)
    qs = Barangay.objects.filter(municipality_id=int(municipality)).all() if municipality else Barangay.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class POBProvinceAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Province.objects.none()
    pob_region = self.forwarded.get('pob_region', None)
    qs = Province.objects.filter(region_id=int(pob_region)).all() if pob_region else Province.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class POBMunicipalityAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Municipality.objects.none()
    pob_province = self.forwarded.get('pob_province', None)
    qs = Municipality.objects.filter(province_id=int(pob_province)).all() if pob_province else Municipality.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class POBBarangayAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Barangay.objects.none()
    pob_municipality = self.forwarded.get('pob_municipality', None)
    qs = Barangay.objects.filter(municipality_id=int(pob_municipality)).all() if pob_municipality else Barangay.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class PermanentProvinceAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Province.objects.none()
    permanent_region = self.forwarded.get('permanent_region', None)
    qs = Province.objects.filter(region_id=int(permanent_region)).all() if permanent_region else Province.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class PermanentMunicipalityAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Municipality.objects.none()
    permanent_province = self.forwarded.get('permanent_province', None)
    qs = Municipality.objects.filter(province_id=int(permanent_province)).all() if permanent_province else Municipality.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class PermanentBarangayAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Barangay.objects.none()
    permanent_municipality = self.forwarded.get('permanent_municipality', None)
    qs = Barangay.objects.filter(municipality_id=int(permanent_municipality)).all() if permanent_municipality else Barangay.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class PresentProvinceAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Province.objects.none()
    present_region = self.forwarded.get('present_region', None)
    qs = Province.objects.filter(region_id=int(present_region)).all() if present_region else Province.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class PresentMunicipalityAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Municipality.objects.none()
    present_province = self.forwarded.get('present_province', None)
    qs = Municipality.objects.filter(province_id=int(present_province)).all() if present_province else Municipality.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class PresentBarangayAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Barangay.objects.none()
    present_municipality = self.forwarded.get('present_municipality', None)
    qs = Barangay.objects.filter(municipality_id=int(present_municipality)).all() if present_municipality else Barangay.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class OfficeProvinceAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Province.objects.none()
    office_region = self.forwarded.get('office_region', None)
    qs = Province.objects.filter(region_id=int(office_region)).all() if office_region else Province.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class OfficeMunicipalityAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Municipality.objects.none()
    office_province = self.forwarded.get('office_province', None)
    qs = Municipality.objects.filter(province_id=int(office_province)).all() if office_province else Municipality.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class OfficeBarangayAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Barangay.objects.none()
    office_municipality = self.forwarded.get('office_municipality', None)
    qs = Barangay.objects.filter(municipality_id=int(office_municipality)).all() if office_municipality else Barangay.objects.none()
    if self.q:
      qs = qs.filter(name__icontains=self.q)
    return qs

class DesignationAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Designation.objects.none()
    qs = Designation.objects.all()
    if self.q:
      qs = qs.filter(designation__icontains=self.q)
    return qs

class CourseAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return Course.objects.none()
    qs = Course.objects.all()
    if self.q:
      qs = qs.filter(course__icontains=self.q)
    return qs
  
class AwardTypeAutocomplete(autocomplete.Select2QuerySetView):
  def get_queryset(self):
    if not self.request.user.is_authenticated:
      return AwardType.objects.none()
    qs = AwardType.objects.all()
    if self.q:
      qs = qs.filter(type__icontains=self.q)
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

def generate_soi(request, uuid):
  template = 'pages/soi.html'
  user = get_object_or_404(User, profile__uuid=uuid)
  profile = Profile.objects.get(user=int(user.id))

  # Generate barcode from AFPSN or UUID
  barcode_svg = None
  try:
    barcode_value = str(profile.afpsn).strip() if profile.afpsn else str(profile.uuid)
    code128_cls = barcode.get_barcode_class('code128')
    barcode_io = io.BytesIO()
    writer = SVGWriter()
    code128_instance = code128_cls(barcode_value, writer=writer)
    code128_instance.write(barcode_io, options={'write_text': True, 'module_height': 8, 'font_size': 5, 'quiet_zone': 2})
    raw_svg = barcode_io.getvalue().decode('utf-8')
    # Strip XML declaration and DOCTYPE, keep only the <svg>...</svg> block
    barcode_svg = re.sub(r'<\?xml[^>]+\?>', '', raw_svg)
    barcode_svg = re.sub(r'<!DOCTYPE[^>]+>', '', barcode_svg).strip()
  except Exception:
    barcode_svg = None

  # Determine watermark image and header color based on BOS
  watermark_url = None
  header_color = '#42424a'
  bos_color_map = {
    'PA': '#186301',
    'PAF': "#3479F8",
    'PN': '#003153',
    'PN(M)': '#003153',
  }
  bos_watermark_map = {
    'PA': 'army.png',
    'PAF': 'paf.png',
    'PN': 'navy.png',
    'PN(M)': 'navy.png',
    'TAS': 'default-logo.png',
  }
  if profile.bos:
    bos_value = profile.bos.bos.upper().strip()
    watermark_filename = bos_watermark_map.get(bos_value, 'default-logo.png')
    watermark_url = request.build_absolute_uri(settings.MEDIA_URL + 'logo/' + watermark_filename)
    header_color = bos_color_map.get(bos_value, '#42424a')

  context = {
    'user' : user,
    'profile' : profile,
    'segment' : 'SOI',
    'options': get_settings(),
    'request': request,
    'barcode_svg': barcode_svg,
    'watermark_url': watermark_url,
    'header_color': header_color,
  }
  
  html_string = render_to_string(template, context, request=request)
  html = HTML(string=html_string, base_url=request.build_absolute_uri())
  result = html.write_pdf()

  # Creating http response
  response = HttpResponse(content_type='application/pdf;')
  response['Content-Disposition'] = 'inline; filename=soi.pdf'
  response['Content-Transfer-Encoding'] = 'binary'
  with tempfile.NamedTemporaryFile(delete=True) as output:
    output.write(result)
    output.flush()
    output.seek(0)
    # output = open(output.name, 'rb')
    response.write(output.read())

  return response

@login_required(login_url='login')
@allowed_users(allowed_roles=['System Administrator'])
def upload_profiles(request):
  template = 'pages/users/upload-profiles.html'
  form = UploadProfilesForm()

  if request.method == 'POST':
    form = UploadProfilesForm(request.POST, request.FILES)
    if form.is_valid():
      excel_file = request.FILES['file']
      if not excel_file.name.endswith('.xlsx'):
        messages.error(request, 'Invalid file type. Please upload a .xlsx file.')
      else:
        try:
          import openpyxl
          wb = openpyxl.load_workbook(excel_file)
          ws = wb.active

          headers = [str(cell.value).strip() if cell.value is not None else '' for cell in ws[1]]

          created_count = 0
          skipped_count = 0
          error_rows = []

          for row_num, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
            row_data = dict(zip(headers, row))

            first_name = str(row_data.get('first_name', '') or '').strip()
            last_name  = str(row_data.get('last_name',  '') or '').strip()
            email      = str(row_data.get('email',      '') or '').strip()

            if not first_name or not last_name or not email:
              error_rows.append(f'Row {row_num}: Missing required field(s) — first_name, last_name, email.')
              continue

            if User.objects.filter(email=email).exists():
              skipped_count += 1
              continue

            try:
              username = generate_unique_username(first_name, last_name)
              password = generate_random_password()
              user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
              )

              # Profile is auto-created by signal; update optional fields
              profile = Profile.objects.get(user=user)

              profile.middle_name = str(row_data.get('middle_name', '') or '').strip() or None
              profile.ext_name    = str(row_data.get('ext_name',    '') or '').strip() or None
              profile.afpsn       = str(row_data.get('afpsn',       '') or '').strip() or None

              rank_val = str(row_data.get('rank', '') or '').strip()
              if rank_val:
                try:
                  profile.rank = Rank.objects.get(rank=rank_val)
                except Rank.DoesNotExist:
                  pass

              bos_val = str(row_data.get('bos', '') or '').strip()
              if bos_val:
                try:
                  profile.bos = BOS.objects.get(bos=bos_val)
                except BOS.DoesNotExist:
                  pass

              office_val = str(row_data.get('office', '') or '').strip()
              if office_val:
                try:
                  profile.office = Office.objects.get(office=office_val)
                except Office.DoesNotExist:
                  pass

              role_val = str(row_data.get('role', '') or '').strip()
              if role_val:
                try:
                  profile.role = Role.objects.get(role=role_val)
                except Role.DoesNotExist:
                  profile.role = Role.objects.get(role='Personnel')
              else:
                profile.role = Role.objects.get(role='Personnel')

              # Helper to parse date values from Excel (datetime objects or strings)
              def parse_excel_date(val):
                if not val:
                  return None
                if hasattr(val, 'date'):
                  return val.date()
                if hasattr(val, 'year'):
                  return val
                from django.utils.dateparse import parse_date as _parse_date
                return _parse_date(str(val).strip())

              # Plain text / char fields
              contact_val = str(row_data.get('contact_number', '') or '').strip()
              if contact_val:
                profile.contact_number = contact_val

              pob_address_val = str(row_data.get('pob_address', '') or '').strip()
              if pob_address_val:
                profile.pob_address = pob_address_val

              pob_zip_val = str(row_data.get('pob_zip_code', '') or '').strip()
              if pob_zip_val:
                profile.pob_zip_code = pob_zip_val

              # Date fields
              dob_val = row_data.get('dob')
              if dob_val:
                profile.dob = parse_excel_date(dob_val)

              date_entered_val = row_data.get('date_entered')
              if date_entered_val:
                profile.date_entered = parse_excel_date(date_entered_val)

              doc_val = row_data.get('doc')
              if doc_val:
                profile.doc = parse_excel_date(doc_val)

              docr_val = row_data.get('docr')
              if docr_val:
                profile.docr = parse_excel_date(docr_val)

              dolp_val = row_data.get('dolp')
              if dolp_val:
                profile.dolp = parse_excel_date(dolp_val)

              # ForeignKey — simple name lookups
              fos_val = str(row_data.get('fos', '') or '').strip()
              if fos_val:
                try:
                  profile.fos = FOS.objects.get(fos=fos_val)
                except FOS.DoesNotExist:
                  pass

              status_val = str(row_data.get('status', '') or '').strip()
              if status_val:
                try:
                  profile.status = Status.objects.get(status=status_val)
                except Status.DoesNotExist:
                  pass

              ethnicity_val = str(row_data.get('ethnicity', '') or '').strip()
              if ethnicity_val:
                try:
                  profile.ethnicity = Ethnicity.objects.get(ethnicity=ethnicity_val)
                except Ethnicity.DoesNotExist:
                  pass

              source_val = str(row_data.get('source', '') or '').strip()
              if source_val:
                try:
                  profile.source = Source.objects.get(source=source_val)
                except Source.DoesNotExist:
                  pass

              marital_val = str(row_data.get('marital_status', '') or '').strip()
              if marital_val:
                try:
                  profile.marital_status = MaritalStatus.objects.get(marital_status=marital_val)
                except MaritalStatus.DoesNotExist:
                  pass

              # Geography — Place of Birth
              pob_region_val = str(row_data.get('pob_region', '') or '').strip()
              if pob_region_val:
                try:
                  profile.pob_region = Region.objects.get(name=pob_region_val)
                except Region.DoesNotExist:
                  pass

              pob_province_val = str(row_data.get('pob_province', '') or '').strip()
              if pob_province_val:
                try:
                  profile.pob_province = Province.objects.get(name=pob_province_val)
                except Province.DoesNotExist:
                  pass

              pob_municipality_val = str(row_data.get('pob_municipality', '') or '').strip()
              if pob_municipality_val:
                try:
                  profile.pob_municipality = Municipality.objects.get(name=pob_municipality_val)
                except Municipality.DoesNotExist:
                  pass

              pob_barangay_val = str(row_data.get('pob_barangay', '') or '').strip()
              if pob_barangay_val:
                try:
                  profile.pob_barangay = Barangay.objects.get(name=pob_barangay_val)
                except Barangay.DoesNotExist:
                  pass

              profile.updated_by = request.user
              profile.save()
              created_count += 1

            except Exception as e:
              error_rows.append(f'Row {row_num}: {str(e)}')
              continue

          if created_count:
            messages.success(request, f'{created_count} profile(s) successfully created.')
          if skipped_count:
            messages.warning(request, f'{skipped_count} row(s) skipped — email already exists.')
          for err in error_rows:
            messages.error(request, err)

          return redirect('upload-profiles')

        except Exception as e:
          messages.error(request, f'Error processing file: {str(e)}')

  context = {
    'options': get_settings(),
    'form': form,
    'segment': 'Users',
  }
  return render(request, template, context)