from django.urls import include, path, re_path
from django.views.static import serve

from core import views, views_drafts as vd, views_library as vl, views_problems as vp, views_questions as vq, views_quizzes as vz, views_syllabus as vs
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
    path("templates", vp.templates),
    path("templates/<str:tid>", vp.template_detail),
    path("templates/<str:tid>/diagram", vp.template_diagram),
    path("templates/<str:tid>/approve", vp.template_approve),
    path("templates/<str:tid>/withdraw", vp.template_withdraw),
    path("courses/<int:pk>/exams", vp.course_exams),
    path("exams/<int:pk>", vp.exam_detail),
    path("exams/<int:pk>/build", vp.exam_build),
    path("courses/<int:pk>/plan", vs.course_plan_view),
    path("courses/<int:pk>/syllabus", vs.course_syllabus),
    path("syllabus/<int:pk>", vs.syllabus_detail),
    path("syllabus/<int:pk>/approve", vs.syllabus_approve),
    path("courses/<int:pk>/outlines", vs.course_outlines),
    path("lessons/<int:pk>/outline", vs.lesson_outline),
    path("lessons/<int:pk>/outline/approve", vs.lesson_outline_approve),
    path("lessons/<int:pk>/draft", vd.lesson_draft),
    path("lessons/<int:pk>/release", vd.lesson_release),
    path("lessons/<int:pk>/for-sale", vd.lesson_for_sale),
    path("drafts/<int:pk>", vd.draft_detail),
    path("drafts/<int:pk>/approve", vd.draft_approve),
    path("sources", vd.sources),
    path("outgoing", vd.outgoing),
    path("library", vl.library_docs),
    path("library/search", vl.library_search),
    path("library/<int:pk>", vl.library_doc),
    path("library/<int:pk>/reindex", vl.library_reindex),
    path("library/pages/<int:pk>", vl.library_page),
    path("library/pages/<int:pk>/image", vl.library_page_image),
    path("lessons/<int:pk>/pages", vl.lesson_pages),
    path("lessons/<int:pk>/pages/apply", vl.lesson_pages_apply),
    path("page-matches/<int:pk>", vl.page_match),
    path("citation-check", vl.citation_check),
    path("lessons/<int:pk>/questions", vq.lesson_questions),
    path("questions/<int:pk>", vq.question),
    path("questions/rate", vq.rate),
    path("lessons/<int:pk>/quiz", vz.lesson_quiz),
    path("lessons/<int:pk>/quiz/build", vz.lesson_quiz_build),
    path("quiz-files/<int:pk>/release", vz.quiz_release),
    path("courses/<int:pk>/tos", vz.course_tos),
    path("courses/<int:pk>/tos/fill", vz.course_tos_fill),
    path("courses/<int:pk>/tos/save", vz.course_tos_save),
]

urlpatterns = [
    path("api/", include(api)),
    # Built screen files (single local user, so Django's simple file view is enough).
    re_path(r"^assets/(?P<path>.+)$", serve, {"document_root": FRONTEND_DIST / "assets"}),
    re_path(r"^(?!api/).*$", views.app_page),  # every other path loads the React app, which routes itself
]
