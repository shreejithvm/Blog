from django.contrib import admin
from django.urls import path
from blogapp import views
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.HomeView.as_view(), name="home_view"),
    path('register/', views.UserRegister.as_view(), name="register_view"),
    path('login/', views.UserLogin.as_view(), name="log_view"),
    path('logout',views.LogoutView.as_view(), name="logout_view"),

    path('blogs/', views.BlogListView.as_view(), name='blog_list'),
    path('blogs/<int:pk>/', views.BlogDetailView.as_view(), name='blog_detail'),
    path('blogs/create/', views.BlogCreateView.as_view(), name='blog_create'),
    path('blogs/<int:pk>/edit/', views.BlogUpdateView.as_view(), name='blog_edit'),
    path('blogs/<int:pk>/delete/', views.BlogDeleteView.as_view(), name='blog_delete'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
