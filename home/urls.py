from django.urls import path, include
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
  path('personnel/professional/<str:uuid>/', views.professional_view, name="personnel-professional"),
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
  path('users/', views.users_view, name="users"),
  path('users/all/', login_required(views.UserAjaxDatatableView.as_view()), name="view-users"),
  path('users/create/', views.create_user, name="create-user"),
  path('users/update/<str:uuid>/', views.update_user, name="update-user"),
  path('users/change-password/<str:uuid>/', views.change_password_user, name="change-password-user"),
  path('users/delete/<int:pk>/', login_required(views.UserDeleteView.as_view()), name="delete-user"),
  path('ranks/', views.ranks_view, name="ranks"),
  path('ranks/all/', login_required(views.RankAjaxDatatableView.as_view()), name="view-ranks"),  
  path('ranks/create/', login_required(views.RankCreateView.as_view()), name="create-rank"),
  path('ranks/update/<int:pk>/', login_required(views.RankUpdateView.as_view()), name="update-rank"),
  path('ranks/delete/<int:pk>/', login_required(views.RankDeleteView.as_view()), name="delete-rank"),
  path('send-email/', views.send_mail_page, name='send-email'),
  path('user2/', views.UsersViewSet.as_view(), name='user2'),
  path('region-autocomplete/', login_required(views.RegionAutocomplete.as_view()), name='region-autocomplete'),
  path('pob_province-autocomplete/', login_required(views.POBProvinceAutocomplete.as_view()), name='pob_province-autocomplete'),
  path('pob_municipality-autocomplete/', login_required(views.POBMunicipalityAutocomplete.as_view()), name='pob_municipality-autocomplete'),
  path('pob_barangay-autocomplete/', login_required(views.POBBarangayAutocomplete.as_view()), name='pob_barangay-autocomplete'),
]

urlpatterns = format_suffix_patterns(urlpatterns)