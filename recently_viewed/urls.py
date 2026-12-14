
from django.urls import path
from . import views

urlpatterns = [
    path(
        '',
        views.save_recently_viewed,
        name='save-recently-viewed'
    ),

    path(
        '<str:visitor_id>/',
        views.get_recently_viewed,
        name='get-recently-viewed'
    ),
    path(
    '<str:visitor_id>/clear/',
    views.delete_recently_viewed,
    name='delete-recently-viewed'
),
]
