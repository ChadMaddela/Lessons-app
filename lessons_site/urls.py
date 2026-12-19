from django.urls import include, path, re_path
from django.views.static import serve

from core import views
from lessons_site.settings import FRONTEND_DIST

api = [
    path("courses", views.courses),
    path("courses/<int:pk>", views.course_detail),
    path("courses/<int:pk>/lessons", views.course_lessons),
    path("lessons/<int:pk>", views.lesson_detail),
    path("lessons/<int:pk>/spec", views.lesson_spec),
    path("lessons/<int:pk>/import", views.lesson_import),
    path("lessons/<int:pk>/build", views.lesson_build),
    path("lessons/<int:pk>/open-folder", views.lesson_open_folder),
    path("jobs/<int:pk>", views.job_detail),
    path("outputs/<int:pk>/approve", views.output_approve),
    path("outputs/<int:pk>/open", views.output_open),
    path("outputs/<int:pk>/download", views.output_download),
]

urlpatterns = [
    path("api/", include(api)),
    # Built screen files (single local user, so Django's simple file view is enough).
    re_path(r"^assets/(?P<path>.+)$", serve, {"document_root": FRONTEND_DIST / "assets"}),
    re_path(r"^(?!api/).*$", views.app_page),  # every other path loads the React app, which routes itself
]
