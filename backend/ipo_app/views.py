# type: ignore
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.views import LoginView
from django.views.decorators.csrf import csrf_protect
from rest_framework import generics, filters, permissions
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django_filters.rest_framework import DjangoFilterBackend
from .models import IPO, UserProfile
from .forms import CustomUserCreationForm
from .serializers import IPOSerializer, IPOLightSerializer
from rest_framework.permissions import BasePermission
from rest_framework.pagination import PageNumberPagination

class CustomLoginView(LoginView):
    template_name = 'ipo_app/login.html'
    
    def get_success_url(self):
        # Check user role and redirect accordingly
        try:
            user_profile = self.request.user.userprofile
            # If user is staff or superuser, treat them as admin
            if self.request.user.is_staff or self.request.user.is_superuser or user_profile.is_admin():
                return '/dashboard/'  # Admin dashboard
            else:
                return '/public-dashboard/'  # Public dashboard
        except UserProfile.DoesNotExist:
            # If user is staff or superuser, treat them as admin even without profile
            if self.request.user.is_staff or self.request.user.is_superuser:
                return '/dashboard/'  # Admin dashboard
            return '/'  # Default to home page if no profile


def custom_logout(request):
    """
    Custom logout view that handles both GET and POST requests
    """
    logout(request)
    messages.success(request, 'You have been successfully logged out.')
    return redirect('home')


# Web Views
def authenticated_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'You must be logged in to access this page.')
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return _wrapped_view

@login_required
def home(request):
    """
    Home page showing all IPOs (authenticated users only)
    """
    return render(request, 'ipo_app/home.html')


@login_required
def public_dashboard(request):
    """
    Public dashboard for regular users (authenticated users only)
    Shows all IPOs
    """
    ipos = IPO.objects.all().order_by('-open_date')
    return render(request, 'ipo_app/public_dashboard.html', {'ipos': ipos})


@login_required
def ipo_detail(request, pk):
    """
    Detail page for a specific IPO (authenticated users only)
    """
    ipo = get_object_or_404(IPO, pk=pk)
    return render(request, 'ipo_app/detail.html', {'ipo': ipo})


@login_required
def admin_dashboard(request):
    """
    Admin dashboard for managing IPOs (authenticated users only)
    """
    return render(request, 'ipo_app/admin_dashboard.html')


@csrf_protect
def register(request):
    """
    Registration page for new users
    """
    try:
        if request.method == 'POST':
            form = CustomUserCreationForm(request.POST)
            if form.is_valid():
                user = form.save()
                login(request, user)
                messages.success(request, 'Registration successful!')
                try:
                    user_profile = user.userprofile
                    if user.is_staff or user.is_superuser or user_profile.is_admin():
                        return redirect('admin_dashboard')
                    else:
                        return redirect('public_dashboard')
                except UserProfile.DoesNotExist:
                    if user.is_staff or user.is_superuser:
                        return redirect('admin_dashboard')
                    return redirect('public_dashboard')
            else:
                messages.error(request, 'Please correct the errors below.')
        else:
            form = CustomUserCreationForm()
        return render(request, 'ipo_app/register.html', {'form': form})
    except Exception as e:
        messages.error(request, f'Error: {str(e)}')
        return redirect('home')


# API Views
class IsAdminUserOrReadOnly(BasePermission):
    """
    Custom permission to only allow admin users to edit objects, others can only read.
    """
    def has_permission(self, request, view):
        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return True
        return request.user and (request.user.is_staff or request.user.is_superuser)

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

class IPOListAPIView(generics.ListCreateAPIView):
    queryset = IPO.objects.all()
    serializer_class = IPOLightSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter, DjangoFilterBackend]
    search_fields = ['company_name', 'issue_type']
    filterset_fields = ['status']
    ordering_fields = ['open_date', 'close_date', 'listing_date']
    ordering = ['-open_date']
    permission_classes = [IsAdminUserOrReadOnly]  # Only admin users can modify, others can only read
    pagination_class = StandardResultsSetPagination


class IPODetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = IPO.objects.all()
    serializer_class = IPOSerializer
    permission_classes = [IsAdminUserOrReadOnly]  # Only admin users can modify, others can only read


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def ipo_stats(request):
    """
    Get statistics about IPOs
    """
    try:
        stats = {
            'total_ipos': IPO.objects.count(),
            'upcoming_count': IPO.objects.filter(status='upcoming').count(),
            'ongoing_count': IPO.objects.filter(status='ongoing').count(),
            'listed_count': IPO.objects.filter(status='listed').count(),
        }
        return Response(stats)
    except Exception as e:
        return Response({'error': str(e)}, status=500)