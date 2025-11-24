# events_app/urls.py
from rest_framework.routers import DefaultRouter
from .views import EventViewSet, SpeakerViewSet, RegistrationViewSet

router = DefaultRouter()
# Daftarkan setiap ViewSet ke endpoint URL
router.register(r'event', EventViewSet)
router.register(r'speaker', SpeakerViewSet)
router.register(r'registrasi', RegistrationViewSet)

# URL Patterns yang dihasilkan router akan mengelola semua routing CRUD
urlpatterns = router.urls
