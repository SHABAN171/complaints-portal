from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
    <h1>Welcome to the Complaints Portal!</h1>
    <p>Available APIs:</p>
    <ul>
        <li><a href='/api/users/'>Users API</a></li>
        <li><a href='/api/complaints/'>Complaints API</a></li>
    </ul>
    """)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/users/', include('users.urls')),
    path('api/complaints/', include('complaints.urls')),
    path('', home),
]
