from django.urls import path, include
from django.views.generic import RedirectView
from . import views
from django.contrib.auth.decorators import login_required
from rest_framework.urlpatterns import format_suffix_patterns


urlpatterns = [
  path('', views.index, name='default'),
  path('login/', views.UserLoginView.as_view(), name='login'),
  path('logout/', views.user_logout_view, name='logout'),
  path('home/', views.home, name='home'),
  path('personnel/', views.personnel_view, name="personnel"),
  path('personnel/create/', views.create_personnel, name="create-personnel"),
  path('personnel/professional/<str:uuid>/<str:tab>', views.professional_view, name="personnel-professional"),
  path('personnel/all/', login_required(views.PersonnelAjaxDatatableView.as_view()), name="view-personnel"),
  
  path('personnel/update/<str:uuid>/', views.personnel_primary, name="update-personnel"),
  
  path('personnel/professional/<str:uuid>/ape/', login_required(views.APEAjaxDatatableView.as_view()), name="personnel-professional-ape"),
  path('personnel/professional/<str:uuid>/ape/create/', login_required(views.APECreateView.as_view()), name="create-personnel-professional-ape"),
  path('personnel/professional/<str:uuid>/ape/update/<int:pk>', login_required(views.APEUpdateView.as_view()), name="update-personnel-professional-ape"),
  path('personnel/professional/<str:uuid>/ape/delete/<int:pk>', login_required(views.APEDeleteView.as_view()), name="delete-personnel-professional-ape"),
  
  path('personnel/professional/<str:uuid>/pft/', login_required(views.PFTAjaxDatatableView.as_view()), name="personnel-professional-pft"),
  path('personnel/professional/<str:uuid>/pft/create/', login_required(views.PFTCreateView.as_view()), name="create-personnel-professional-pft"),
  path('personnel/professional/<str:uuid>/pft/update/<int:pk>', login_required(views.PFTUpdateView.as_view()), name="update-personnel-professional-pft"),
  path('personnel/professional/<str:uuid>/pft/delete/<int:pk>', login_required(views.PFTDeleteView.as_view()), name="delete-personnel-professional-pft"),
  
  path('personnel/professional/<str:uuid>/duty/', login_required(views.DutyAssignmentAjaxDatatableView.as_view()), name="personnel-professional-duty"),
  path('personnel/professional/<str:uuid>/duty/create/', login_required(views.DutyAssignmentCreateView.as_view()), name="create-personnel-professional-duty"),
  path('personnel/professional/<str:uuid>/duty/update/<int:pk>', login_required(views.DutyAssignmentUpdateView.as_view()), name="update-personnel-professional-duty"),
  path('personnel/professional/<str:uuid>/duty/delete/<int:pk>', login_required(views.DutyAssignmentDeleteView.as_view()), name="delete-personnel-professional-duty"),
  
  path('personnel/professional/<str:uuid>/additional/', login_required(views.AdditionalDutyAjaxDatatableView.as_view()), name="personnel-professional-additional"),
  path('personnel/professional/<str:uuid>/additional/create/', login_required(views.AdditionalDutyCreateView.as_view()), name="create-personnel-professional-additional"),
  path('personnel/professional/<str:uuid>/additional/update/<int:pk>', login_required(views.AdditionalDutyUpdateView.as_view()), name="update-personnel-professional-additional"),
  path('personnel/professional/<str:uuid>/additional/delete/<int:pk>', login_required(views.AdditionalDutyDeleteView.as_view()), name="delete-personnel-professional-additional"),
  
  path('personnel/professional/<str:uuid>/special/', login_required(views.SpecialDutyAjaxDatatableView.as_view()), name="personnel-professional-special"),
  path('personnel/professional/<str:uuid>/special/create/', login_required(views.SpecialDutyCreateView.as_view()), name="create-personnel-professional-special"),
  path('personnel/professional/<str:uuid>/special/update/<int:pk>', login_required(views.SpecialDutyUpdateView.as_view()), name="update-personnel-professional-special"),
  path('personnel/professional/<str:uuid>/special/delete/<int:pk>', login_required(views.SpecialDutyDeleteView.as_view()), name="delete-personnel-professional-special"),
  
  path('personnel/professional/<str:uuid>/previous/', login_required(views.PreviousAssignmentAjaxDatatableView.as_view()), name="personnel-professional-previous"),
  path('personnel/professional/<str:uuid>/previous/create/', login_required(views.PreviousAssignmentCreateView.as_view()), name="create-personnel-professional-previous"),
  path('personnel/professional/<str:uuid>/previous/update/<int:pk>', login_required(views.PreviousAssignmentUpdateView.as_view()), name="update-personnel-professional-previous"),
  path('personnel/professional/<str:uuid>/previous/delete/<int:pk>', login_required(views.PreviousAssignmentDeleteView.as_view()), name="delete-personnel-professional-previous"),
    
  path('personnel/professional/<str:uuid>/civilianeducation/', login_required(views.CivilianEducationAjaxDatatableView.as_view()), name="personnel-professional-civilianeducation"),
  path('personnel/professional/<str:uuid>/civilianeducation/create/', login_required(views.CivilianEducationCreateView.as_view()), name="create-personnel-professional-civilianeducation"),
  path('personnel/professional/<str:uuid>/civilianeducation/update/<int:pk>', login_required(views.CivilianEducationUpdateView.as_view()), name="update-personnel-professional-civilianeducation"),
  path('personnel/professional/<str:uuid>/civilianeducation/delete/<int:pk>', login_required(views.CivilianEducationDeleteView.as_view()), name="delete-personnel-professional-civilianeducation"),
    
  path('personnel/professional/<str:uuid>/civiliantraining/', login_required(views.CivilianTrainingAjaxDatatableView.as_view()), name="personnel-professional-civiliantraining"),
  path('personnel/professional/<str:uuid>/civiliantraining/create/', login_required(views.CivilianTrainingCreateView.as_view()), name="create-personnel-professional-civiliantraining"),
  path('personnel/professional/<str:uuid>/civiliantraining/update/<int:pk>', login_required(views.CivilianTrainingUpdateView.as_view()), name="update-personnel-professional-civiliantraining"),
  path('personnel/professional/<str:uuid>/civiliantraining/delete/<int:pk>', login_required(views.CivilianTrainingDeleteView.as_view()), name="delete-personnel-professional-civiliantraining"),
    
  path('personnel/professional/<str:uuid>/careercourse/', login_required(views.CareerCourseAjaxDatatableView.as_view()), name="personnel-professional-careercourse"),
  path('personnel/professional/<str:uuid>/careercourse/create/', login_required(views.CareerCourseCreateView.as_view()), name="create-personnel-professional-careercourse"),
  path('personnel/professional/<str:uuid>/careercourse/update/<int:pk>', login_required(views.CareerCourseUpdateView.as_view()), name="update-personnel-professional-careercourse"),
  path('personnel/professional/<str:uuid>/careercourse/delete/<int:pk>', login_required(views.CareerCourseDeleteView.as_view()), name="delete-personnel-professional-careercourse"),
    
  path('personnel/professional/<str:uuid>/noncareercourse/', login_required(views.NonCareerCourseAjaxDatatableView.as_view()), name="personnel-professional-noncareercourse"),
  path('personnel/professional/<str:uuid>/noncareercourse/create/', login_required(views.NonCareerCourseCreateView.as_view()), name="create-personnel-professional-noncareercourse"),
  path('personnel/professional/<str:uuid>/noncareercourse/update/<int:pk>', login_required(views.NonCareerCourseUpdateView.as_view()), name="update-personnel-professional-noncareercourse"),
  path('personnel/professional/<str:uuid>/noncareercourse/delete/<int:pk>', login_required(views.NonCareerCourseDeleteView.as_view()), name="delete-personnel-professional-noncareercourse"),
    
  path('personnel/professional/<str:uuid>/award/', login_required(views.AwardAjaxDatatableView.as_view()), name="personnel-professional-award"),
  path('personnel/professional/<str:uuid>/award/create/', login_required(views.AwardCreateView.as_view()), name="create-personnel-professional-award"),
  path('personnel/professional/<str:uuid>/award/update/<int:pk>', login_required(views.AwardUpdateView.as_view()), name="update-personnel-professional-award"),
  path('personnel/professional/<str:uuid>/award/delete/<int:pk>', login_required(views.AwardDeleteView.as_view()), name="delete-personnel-professional-award"),

  path('personnel/professional/<str:uuid>/militaryaward/', login_required(views.MilitaryAwardAjaxDatatableView.as_view()), name="personnel-professional-militaryaward"),
  path('personnel/professional/<str:uuid>/militaryaward/create/', login_required(views.MilitaryAwardCreateView.as_view()), name="create-personnel-professional-militaryaward"),
  path('personnel/professional/<str:uuid>/militaryaward/update/<int:pk>', login_required(views.MilitaryAwardUpdateView.as_view()), name="update-personnel-professional-militaryaward"),
  path('personnel/professional/<str:uuid>/militaryaward/delete/<int:pk>', login_required(views.MilitaryAwardDeleteView.as_view()), name="delete-personnel-professional-militaryaward"),

  path('personnel/professional/<str:uuid>/civilianaward/', login_required(views.CivilianAwardAjaxDatatableView.as_view()), name="personnel-professional-civilianaward"),
  path('personnel/professional/<str:uuid>/civilianaward/create/', login_required(views.CivilianAwardCreateView.as_view()), name="create-personnel-professional-civilianaward"),
  path('personnel/professional/<str:uuid>/civilianaward/update/<int:pk>', login_required(views.CivilianAwardUpdateView.as_view()), name="update-personnel-professional-civilianaward"),
  path('personnel/professional/<str:uuid>/civilianaward/delete/<int:pk>', login_required(views.CivilianAwardDeleteView.as_view()), name="delete-personnel-professional-civilianaward"),

  path('personnel/professional/<str:uuid>/statementofservice/', login_required(views.StatementOfServiceAjaxDatatableView.as_view()), name="personnel-professional-statementofservice"),
  path('personnel/professional/<str:uuid>/statementofservice/create/', login_required(views.StatementOfServiceCreateView.as_view()), name="create-personnel-professional-statementofservice"),
  path('personnel/professional/<str:uuid>/statementofservice/update/<int:pk>', login_required(views.StatementOfServiceUpdateView.as_view()), name="update-personnel-professional-statementofservice"),
  path('personnel/professional/<str:uuid>/statementofservice/delete/<int:pk>', login_required(views.StatementOfServiceDeleteView.as_view()), name="delete-personnel-professional-statementofservice"),

  path('personnel/dependent/<str:uuid>/', views.dependent_view, name="personnel-dependent"),
  path('personnel/dependent/<str:uuid>/dependent/', login_required(views.DependentAjaxDatatableView.as_view()), name="personnel-dependent-dependent"),
  path('personnel/dependent/<str:uuid>/dependent/create/', login_required(views.DependentCreateView.as_view()), name="create-personnel-dependent-dependent"),
  path('personnel/dependent/<str:uuid>/dependent/update/<int:pk>', login_required(views.DependentUpdateView.as_view()), name="update-personnel-dependent-dependent"),
  path('personnel/dependent/<str:uuid>/dependent/delete/<int:pk>', login_required(views.DependentDeleteView.as_view()), name="delete-personnel-dependent-dependent"),
  
  path('personnel/characteristics/<str:uuid>/', views.characteristics_view, name="personnel-characteristics"),
  
  path('users/', views.users_view, name="users"),
  path('users/all/', login_required(views.UserAjaxDatatableView.as_view()), name="view-users"),
  path('users/create/', views.create_user, name="create-user"),
  path('users/update/<str:uuid>/', views.update_user, name="update-user"),
  path('users/change-password/<str:uuid>/', views.change_password_user, name="change-password-user"),
  path('users/delete/<int:pk>/', login_required(views.UserDeleteView.as_view()), name="delete-user"),
  path('upload-profiles/', login_required(views.upload_profiles), name="upload-profiles"),
  path('users/upload/', RedirectView.as_view(pattern_name='upload-profiles', permanent=True)),
  path('ranks/', views.ranks_view, name="ranks"),
  path('ranks/all/', login_required(views.RankAjaxDatatableView.as_view()), name="view-ranks"),  
  path('ranks/create/', login_required(views.RankCreateView.as_view()), name="create-rank"),
  path('ranks/update/<int:pk>/', login_required(views.RankUpdateView.as_view()), name="update-rank"),
  path('ranks/delete/<int:pk>/', login_required(views.RankDeleteView.as_view()), name="delete-rank"),
  path('send-email/', views.send_mail_page, name='send-email'),
  path('user2/', views.UsersViewSet.as_view(), name='user2'),
  
  path('region-autocomplete/', login_required(views.RegionAutocomplete.as_view()), name='region-autocomplete'),
  path('province-autocomplete/', login_required(views.ProvinceAutocomplete.as_view()), name='province-autocomplete'),
  path('municipality-autocomplete/', login_required(views.MunicipalityAutocomplete.as_view()), name='municipality-autocomplete'),
  path('barangay-autocomplete/', login_required(views.BarangayAutocomplete.as_view()), name='barangay-autocomplete'),
  path('pob_province-autocomplete/', login_required(views.POBProvinceAutocomplete.as_view()), name='pob_province-autocomplete'),
  path('pob_municipality-autocomplete/', login_required(views.POBMunicipalityAutocomplete.as_view()), name='pob_municipality-autocomplete'),
  path('pob_barangay-autocomplete/', login_required(views.POBBarangayAutocomplete.as_view()), name='pob_barangay-autocomplete'),
  path('permanent_province-autocomplete/', login_required(views.PermanentProvinceAutocomplete.as_view()), name='permanent_province-autocomplete'),
  path('permanent_municipality-autocomplete/', login_required(views.PermanentMunicipalityAutocomplete.as_view()), name='permanent_municipality-autocomplete'),
  path('permanent_barangay-autocomplete/', login_required(views.PermanentBarangayAutocomplete.as_view()), name='permanent_barangay-autocomplete'),
  path('present_province-autocomplete/', login_required(views.PresentProvinceAutocomplete.as_view()), name='present_province-autocomplete'),
  path('present_municipality-autocomplete/', login_required(views.PresentMunicipalityAutocomplete.as_view()), name='present_municipality-autocomplete'),
  path('present_barangay-autocomplete/', login_required(views.PresentBarangayAutocomplete.as_view()), name='present_barangay-autocomplete'),
  path('office_province-autocomplete/', login_required(views.OfficeProvinceAutocomplete.as_view()), name='office_province-autocomplete'),
  path('office_municipality-autocomplete/', login_required(views.OfficeMunicipalityAutocomplete.as_view()), name='office_municipality-autocomplete'),
  path('office_barangay-autocomplete/', login_required(views.OfficeBarangayAutocomplete.as_view()), name='office_barangay-autocomplete'),
  path('course-autocomplete/', login_required(views.CourseAutocomplete.as_view()), name='course-autocomplete'),
  path('award-type-autocomplete/', login_required(views.AwardTypeAutocomplete.as_view()), name='award-type-autocomplete'),
  
  path('designation-autocomplete/', login_required(views.DesignationAutocomplete.as_view()), name='designation-autocomplete'),
  path('generate-soi/<str:uuid>/', login_required(views.generate_soi), name='generate-soi'),
]

urlpatterns = format_suffix_patterns(urlpatterns)