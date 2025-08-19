from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('announcements/lost', views.AnnouncementLostListView.as_view(), {'filter': ''}, name='announcements-lost'),
    path('announcements/found', views.AnnouncementFoundListView.as_view(), name='announcements-found'),
    path('announcement/<pk>', views.AnnouncementDetailView.as_view(), name='announcement-detail'),
    path('announcement/<pk>/bookmark', views.AddBookmark, name='add-bookmark'),
    path('accounts/profile/', views.profile, name='profile'),
    path('accounts/register/', views.register, name='register'),
    path('announcement/create/step1', views.AnnouncementCreateS1, name='announcement-create-s1'),
    path('announcement/create/step2', views.AnnouncementCreateS2, name='announcement-create-s2'),

    path('announcement/<pk>/update', views.AnnouncementUpdate, name='announcement-update'),
    path('announcement/<pk>/delete', views.AnnouncementDelete.as_view(), name='announcement-delete'),


    path('announcements/bookmarks', views.AnnouncementBookmarksListView.as_view(), name='announcements-bookmarks'),
    path('announcements/created/', views.AnnouncementCreatedListView.as_view(), name='announcements-created'),


    # path('announcement/create/step3', views.addPhotos, name='announcement-create-s3'),

    # path('announcements/lost/bookmarks', views.index, name='announcements-lost-bookmarks'),
    # path('announcements/found/bookmarks', views.index, name='announcements-found-bookmarks'),

    # path('announcements/lost/created', views.index, name='announcements-lost-created'),
    # path('created_announcements/lost', views.index, name='created-announcements-lost'),
    # path('created_announcements/found', views.index, name='created-announcements-found'),
    # path('created_announcement/<pk>', views.index, name='created-announcement-detail'),
]


urlpatterns += [
    path('breeds/', views.BreedListView.as_view(), name='breeds'),
    path('breed/<pk>/', views.BreedDetailView.as_view(), name='breed-detail'),
    path('breed/create/', views.BreedCreate.as_view(), name='breed-create'),
    path('breed/<pk>/update/', views.BreedUpdate.as_view(), name='breed-update'),
    path('breed/<pk>/delete/', views.BreedDelete.as_view(), name='breed-delete'),
]