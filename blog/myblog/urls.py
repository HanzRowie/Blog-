from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.user_dashboard, name='user_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('addblogpost/', views.addblogpost, name='addblogpost'),
    path('editblogpost/<int:pk>/', views.editblogpost, name='editblogpost'),
    path('deleteblogpost/<int:pk>/', views.deleteblogpost, name='deleteblogpost'),
    path('viewblogpost/', views.viewblogpost, name='viewblogpost'),
    path('blog/<int:pk>/', views.single_blog_post, name='single_blog_post'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('contact/', views.contact_view, name='contact'),
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('singleblogpost/<int:pk>/', views.single_blog_post, name='singleblogpost'),

] + static(settings.MEDIA_URL, document_root=settings.STATIC_ROOT)
