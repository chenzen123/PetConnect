from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Pet, Shelter, Request, Campaign, DonationDrive, PetCareArticle
from django.shortcuts import render

class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.role in ["admin", "shelter_admin"]
    
class HomeView(ListView):
    model = Pet
    template_name = "app/home.html"
    context_object_name = "pets"

    def get_queryset(self):
        return Pet.objects.filter(adoption_status="available")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["campaigns"] = Campaign.objects.all()
        context["articles"] = PetCareArticle.objects.all()[:3]
        return context

class PetListView(LoginRequiredMixin, ListView):
    model = Pet
    template_name = 'app/pet_list.html'
    context_object_name = 'pets'

    def get_queryset(self):
        return Pet.objects.filter(adoption_status='available')


class PetDetailView(LoginRequiredMixin, DetailView):
    model = Pet
    template_name = 'app/pet_detail.html'
    context_object_name = 'pet'

class RequestCreateView(LoginRequiredMixin, CreateView):
    model = Request
    template_name = 'app/request_form.html'
    fields = ['remarks'] 
    success_url = reverse_lazy('user_requests')

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.pet = Pet.objects.get(pk=self.kwargs['pk'])
        
        form.instance.status = 'pending'
        return super().form_valid(form)

# List all requests by the logged-in user
class UserRequestListView(LoginRequiredMixin, ListView):
    model = Request
    template_name = 'user/request_list.html'
    context_object_name = 'requests'

    def get_queryset(self):
        return Request.objects.filter(user=self.request.user)


class AdoptionRequestCreateView(LoginRequiredMixin, CreateView):
    model = Request
    fields = ["remarks"]
    template_name = "app/adoption_request.html"
    success_url = reverse_lazy("pet_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.pet_id = self.kwargs["pk"]
        form.instance.status = "pending"
        return super().form_valid(form)



class ShelterListView(ListView):
    model = Shelter
    template_name = "app/shelter_list.html"
    context_object_name = "shelters"



class CampaignListView(ListView):
    model = Campaign
    template_name = "app/campaign_list.html"
    context_object_name = "campaigns"



class DonationDriveListView(ListView):
    model = DonationDrive
    template_name = "app/donation_list.html"
    context_object_name = "donations"

    def get_queryset(self):
        return DonationDrive.objects.filter(
            campaign_id=self.kwargs["campaign_id"]
        )



class ArticleListView(ListView):
    model = PetCareArticle
    template_name = "app/article_list.html"
    context_object_name = "articles"


class ArticleDetailView(DetailView):
    model = PetCareArticle
    template_name = "app/article_detail.html"
    context_object_name = "article"

class PetCreateView(LoginRequiredMixin, CreateView):
    model = Pet
    fields = [
        "name", "species", "breed", "age", "gender", "size",
        "health_status", "vaccination_status", "description",
        "photo_url", "adoption_status", "shelter"
    ]
    template_name = "pets/pet_form.html"
    success_url = reverse_lazy("pet_list")


    def test_func(self):
        return self.request.user.role in ["admin", "shelter_staff"]
    
    

class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.role in ["admin", "shelter_admin"]
    

class StaffDashboardView(StaffRequiredMixin, TemplateView):
    template_name = "staff/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["pet_count"] = Pet.objects.count()
        context["shelter_count"] = Shelter.objects.count()
        context["request_count"] = Request.objects.count()
        context["campaign_count"] = Campaign.objects.count()
        context["donation_count"] = DonationDrive.objects.count()
        context["article_count"] = PetCareArticle.objects.count()
        return context

class StaffPetListView(StaffRequiredMixin, ListView):
    model = Pet
    template_name = "staff/pets/list.html"
    context_object_name = "pets"


class StaffPetDetailView(StaffRequiredMixin, DetailView):
    model = Pet
    template_name = "staff/pets/detail.html"
    context_object_name = "pet"


class StaffPetCreateView(StaffRequiredMixin, CreateView):
    model = Pet
    template_name = 'staff/pets/pet_form.html'
    fields = ['name', 'species', 'breed', 'age', 'gender', 'size', 'health_status', 'vaccination_status', 'description', 'photo', 'adoption_status', 'shelter']
    success_url = reverse_lazy('staff_pet_list')

    def post(self, request, *args, **kwargs):
        self.object = None
        form = self.get_form()
        if form.is_valid():
            return self.form_valid(form)
        return self.form_invalid(form)
# Update pet
class StaffPetUpdateView(StaffRequiredMixin, UpdateView):
    model = Pet
    fields = "__all__"
    template_name = "staff/pets/pet_update.html"
    success_url = reverse_lazy("staff_pet_list")

# Delete pet
class StaffPetDeleteView(StaffRequiredMixin, DeleteView):
    model = Pet
    template_name = "staff/pets/pet_delete.html"
    success_url = reverse_lazy("staff_pet_list")


class StaffShelterListView(StaffRequiredMixin, ListView):
    model = Shelter
    template_name = "staff/shelters/list.html"
    context_object_name = "shelters"

class StaffShelterCreateView(StaffRequiredMixin, CreateView):
    model = Shelter
    fields = "__all__"
    template_name = "staff/shelters/form.html"
    success_url = reverse_lazy("staff_shelter_list")

class StaffShelterUpdateView(StaffRequiredMixin, UpdateView):
    model = Shelter
    fields = "__all__"
    template_name = "staff/shelters/update.html"
    success_url = reverse_lazy("staff_shelter_list")

class StaffShelterDeleteView(StaffRequiredMixin, DeleteView):
    model = Shelter
    template_name = "staff/shelters/confirm_delete.html"
    success_url = reverse_lazy("staff_shelter_list")

class RequestListView(StaffRequiredMixin, ListView):
    model = Request
    template_name = "staff/requests/list.html"
    context_object_name = "requests"

class RequestUpdateView(StaffRequiredMixin, UpdateView):
    model = Request
    fields = ["status", "remarks"]
    template_name = "staff/requests/form.html"
    success_url = reverse_lazy("staff_request_list")

class RequestDetailView(StaffRequiredMixin, DetailView):
    model = Request
    template_name = "staff/requests/detail.html"


class StaffArticleListView(StaffRequiredMixin, ListView):
    model = PetCareArticle
    template_name = "staff/articles/list.html"
    context_object_name = "articles"

class StaffArticleCreateView(StaffRequiredMixin, CreateView):
    model = PetCareArticle
    fields = "__all__"
    template_name = "staff/articles/form.html"
    success_url = reverse_lazy("staff_article_list")

class StaffArticleUpdateView(StaffRequiredMixin, UpdateView):
    model = PetCareArticle
    fields = "__all__"
    template_name = "staff/articles/update.html"
    success_url = reverse_lazy("staff_article_list")

class StaffArticleDeleteView(StaffRequiredMixin, DeleteView):
    model = PetCareArticle
    template_name = "staff/articles/confirm_delete.html"
    success_url = reverse_lazy("staff_article_list")

class StaffCampaignListView(StaffRequiredMixin, ListView):
    model = Campaign
    template_name = "staff/campaigns/list.html"
    context_object_name = "campaigns"

class StaffCampaignCreateView(StaffRequiredMixin, CreateView):
    model = Campaign
    fields = "__all__"
    template_name = "staff/campaigns/form.html"
    success_url = reverse_lazy("staff_campaign_list")

class StaffCampaignUpdateView(StaffRequiredMixin, UpdateView):
    model = Campaign
    fields = "__all__"
    template_name = "staff/campaigns/update.html"
    success_url = reverse_lazy("staff_campaign_list")

class StaffCampaignDeleteView(StaffRequiredMixin, DeleteView):
    model = Campaign
    template_name = "staff/campaigns/confirm_delete.html"
    success_url = reverse_lazy("staff_campaign_list")

class StaffDonationListView(StaffRequiredMixin, ListView):
    model = DonationDrive
    template_name = "staff/donations/list.html"
    context_object_name = "donations"

class StaffDonationCreateView(StaffRequiredMixin, CreateView):
    model = DonationDrive
    fields = "__all__"
    template_name = "staff/donations/form.html"
    success_url = reverse_lazy("staff_donation_list")

class StaffDonationUpdateView(StaffRequiredMixin, UpdateView):
    model = DonationDrive
    fields = "__all__"
    template_name = "staff/donations/form.html"
    success_url = reverse_lazy("staff_donation_list")

class StaffDonationDeleteView(StaffRequiredMixin, DeleteView):
    model = DonationDrive
    template_name = "staff/donations/confirm_delete.html"
    success_url = reverse_lazy("staff_donation_list")