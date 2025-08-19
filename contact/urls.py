from django.urls import path

from contact.views import index, contact_view, search_view, create_view, update_view, delete_view

app_name = 'contact'

urlpatterns = [
    path('', index, name='index'),
    path('search/', search_view, name='search'),

    path('contact/<int:contact_id>/detail/', contact_view, name='detail'),
    path('contact/create/', create_view, name='create'),
    path('contact/<int:contact_id>/update/', update_view, name='update'),
    path('contact/<int:contact_id>/delete/', delete_view, name='delete'),
]
