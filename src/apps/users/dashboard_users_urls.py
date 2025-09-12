from django.urls import path
from .views.user_views import GetAllUsersView, GetUserByIdView, ModifyView

urlpatterns = [
    path("", GetAllUsersView.as_view(), name="dashboard_get_all_users"),
    path("<uuid:id>/", GetUserByIdView.as_view(), name="dashboard_get_user_by_id"),
    path("<uuid:id>/update/", ModifyView.as_view(), name="dashboard_update_user"),
]
