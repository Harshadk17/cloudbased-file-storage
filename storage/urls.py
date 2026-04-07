from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_view),
    path('login/', views.login_view),
    path('logout/', views.logout_view),

    path('dashboard/', views.dashboard),
    path('upload/', views.upload_file),
    path('share/<int:file_id>/', views.share_file),
]