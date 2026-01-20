from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("pets/", PetListView.as_view(), name="pet_list"),
    path("pets/<int:pk>/", PetDetailView.as_view(), name="pet_detail"),
    path("pets/<int:pk>/adopt/", AdoptionRequestCreateView.as_view(), name="adoption_request"),
    path("shelters/", ShelterListView.as_view(), name="shelter_list"),
    path("campaigns/", CampaignListView.as_view(), name="campaign_list"),
    path("campaigns/<int:campaign_id>/donations/", DonationDriveListView.as_view(), name="donation_list"),
    path("articles/", ArticleListView.as_view(), name="article_list"),
    path("articles/<int:pk>/", ArticleDetailView.as_view(), name="article_detail"),
    path('pets/<int:pk>/', PetDetailView.as_view(), name='pet_detail'),
    path('pets/<int:pk>/request/', RequestCreateView.as_view(), name='request_create'),
    path('my-requests/', UserRequestListView.as_view(), name='user_requests'),
   
    path("staff/pets/", StaffPetListView.as_view(), name="staff_pet_list"),
    path("staff/pets/add/", StaffPetCreateView.as_view(), name="staff_pet_add"),
    path("staff/pets/<int:pk>/edit/", StaffPetUpdateView.as_view(), name="staff_pet_edit"),
    path("staff/pets/<int:pk>/delete/", StaffPetDeleteView.as_view(), name="staff_pet_delete"),
    path("staff/pets/<int:pk>/", StaffPetDetailView.as_view(), name="staff_pet_detail"),

    # Shelter URLs
    path("staff/shelters/", StaffShelterListView.as_view(), name="staff_shelter_list"),
    path("staff/shelters/add/", StaffShelterCreateView.as_view(), name="staff_shelter_add"),
    path("staff/shelters/<int:pk>/edit/", StaffShelterUpdateView.as_view(), name="staff_shelter_edit"),
    path("staff/shelters/<int:pk>/delete/", StaffShelterDeleteView.as_view(), name="staff_shelter_delete"),

    # Request URLs
    path("staff/requests/", RequestListView.as_view(), name="staff_request_list"),
    path("staff/requests/<int:pk>/", RequestDetailView.as_view(), name="staff_request_detail"),
    path("staff/requests/<int:pk>/edit/", RequestUpdateView.as_view(), name="staff_request_edit"),

    # Articles URLs
    path("staff/articles/", StaffArticleListView.as_view(), name="staff_article_list"),
    path("staff/articles/add/", StaffArticleCreateView.as_view(), name="staff_article_add"),
    path("staff/articles/<int:pk>/edit/", StaffArticleUpdateView.as_view(), name="staff_article_edit"),
    path("staff/articles/<int:pk>/delete/", StaffArticleDeleteView.as_view(), name="staff_article_delete"),

    # Campaigns URLs
    path("staff/campaigns/", StaffCampaignListView.as_view(), name="staff_campaign_list"),
    path("staff/campaigns/add/", StaffCampaignCreateView.as_view(), name="staff_campaign_add"),
    path("staff/campaigns/<int:pk>/edit/", StaffCampaignUpdateView.as_view(), name="staff_campaign_edit"),
    path("staff/campaigns/<int:pk>/delete/", StaffCampaignDeleteView.as_view(), name="staff_campaign_delete"),

    # Donation URLs
    path("staff/donations/", StaffDonationListView.as_view(), name="staff_donation_list"),
    path("staff/donations/add/", StaffDonationCreateView.as_view(), name="staff_donation_add"),
    path("staff/donations/<int:pk>/edit/",StaffDonationUpdateView.as_view(), name="staff_donation_edit"),
    path("staff/donations/<int:pk>/delete/", StaffDonationDeleteView.as_view(), name="staff_donation_delete"),
    path("account/staff/dashboard/", StaffDashboardView.as_view(), name="staff_dashboard"),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)