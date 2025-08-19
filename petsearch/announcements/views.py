from django.shortcuts import render, redirect, get_object_or_404
from django.views import generic
from .models import AnimalSpecies, Breed, Announcement, Photo, BookmarkAnnouncement
from django.contrib.auth.decorators import login_required
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.http import HttpResponse
from .forms import AnnouncementCreateForm, UserRegisterForm, AnnouncementSearchForm
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.contrib import messages
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

def index(request):
    return render(
        request,
        'announcements/index.html',
        # context={'head_med': head_med},
    )

@login_required
def profile(request):
    return render(
        request,
        'registration/profile.html',
        # context={'head_med': head_med},
    )


class AnnouncementListView(generic.ListView):
    model = Announcement
    template_name = 'announcements/announcement_list.html'

    def get_context_data(self, **kwargs):
        context = super(AnnouncementListView, self).get_context_data(**kwargs)
        context['photos'] = Photo.objects.all()

        form = AnnouncementSearchForm(self.request.GET or None)
        announcements = context['announcement_list']

        if form.is_valid():
            if form.cleaned_data['animal_species']:
                announcements = announcements.filter(animal_species=form.cleaned_data['animal_species'])
            if form.cleaned_data['breed']:
                announcements = announcements.filter(breed=form.cleaned_data['breed'])
            if form.cleaned_data['gender']:
                announcements = announcements.filter(gender=form.cleaned_data['gender'])
            if form.cleaned_data['size']:
                announcements = announcements.filter(size=form.cleaned_data['size'])
            if form.cleaned_data['main_color']:
                announcements = announcements.filter(main_color=form.cleaned_data['main_color'])
            if form.cleaned_data['face_color']:
                announcements = announcements.filter(face_color=form.cleaned_data['face_color'])
            if form.cleaned_data['paws_color']:
                announcements = announcements.filter(paws_color=form.cleaned_data['paws_color'])
            if form.cleaned_data['back_color']:
                announcements = announcements.filter(back_color=form.cleaned_data['back_color'])
            if form.cleaned_data['belly_color']:
                announcements = announcements.filter(belly_color=form.cleaned_data['belly_color'])
            if form.cleaned_data['tail_color']:
                announcements = announcements.filter(tail_color=form.cleaned_data['tail_color'])
            if form.cleaned_data['datetime_from']:
                announcements = announcements.filter(datetime__gte=form.cleaned_data['datetime_from'])
            if form.cleaned_data['datetime_to']:
                announcements = announcements.filter(datetime__lte=form.cleaned_data['datetime_to'])
            # if form.cleaned_data['lat']:
            #     announcements = announcements.filter(lat=form.cleaned_data['lat'])
            # if form.cleaned_data['lng']:
            #     announcements = announcements.filter(lng=form.cleaned_data['lng'])


        context['announcement_list'] = announcements
        context['form'] = form

        return context


class AnnouncementLostListView(AnnouncementListView):
    def get_queryset(self):
        return Announcement.objects.filter(type__exact='П')


class AnnouncementFoundListView(AnnouncementListView):
    def get_queryset(self):
        return Announcement.objects.filter(type__exact='Н')


class AnnouncementBookmarksListView(AnnouncementListView):
    def get_queryset(self):
        ids = []
        for bookmark in BookmarkAnnouncement.objects.filter(user__exact=self.request.user):
            ids.append(bookmark.announcement.id)

        announcements = Announcement.objects.filter(id__in=ids)
            # id__in=BookmarkAnnouncement.objects.filter(user__exact=self.request.user))

        return announcements


class AnnouncementCreatedListView(AnnouncementListView):
    def get_queryset(self):
        return Announcement.objects.filter(creator__exact=self.request.user)

class AnnouncementDetailView(generic.DetailView):
    model = Announcement
    # def get_context_data(self, **kwargs):
    #     context = super(AnnouncementDetailView, self).get_context_data(**kwargs)
    #     # context['photos'] = Photo.objects.filter(announcement__id__exact=)
    #     # Photo.objects.filter(announcement__id__exact=)
    #     return context


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Создан аккаунт {username}!')
            return redirect('profile')
    else:
        form = UserRegisterForm()
    return render(request, 'registration/register.html', {'form': form})

def AnnouncementCreateS1(request):
    # if request.method == 'POST':
    #
    #     # Создаём экземпляр формы и заполняем данными из запроса (связывание, binding):
    #     form = ChooseBreedForm(request.POST)
    #     type = request.GET['type']
    #     if form.is_valid():
    #
    #         breed = form.cleaned_data['breed']
    #         return HttpResponseRedirect(reverse('announcement-create-s2', {'breed': breed, 'type': type}))
    # else:
    #     form = ChooseBreedForm()
    #
    # return render(request, 'announcements/announcement_create_step1.html', {'form': form})

    return render(
        request,
        'announcements/announcement_create_step1.html',
        context={'type': request.GET['type']}
    )


# class AnnouncementCreateS2(CreateView, a_type, species):
#     model = Announcement
#     fields = ['breed', 'gender', 'size', 'main_color', 'face_color', 'paws_color', 'back_color',
#               'belly_color', 'tail_color', 'datetime', 'lat', 'lng', 'description', 'number']
#
#     template_name = 'announcements/announcement_form.html'
#
#     def get_context_data(self, **kwargs):
#         context = super(AnnouncementCreateS2, self).get_context_data(**kwargs)
#         context['type'] = a_type
#         context['species'] = species
#         return context

def AnnouncementCreateS2(request):
    type = request.GET['type']
    species = request.GET['species']
    creator = request.user
    if request.method == 'POST':


        form = AnnouncementCreateForm(request.POST, request.FILES)

        if form.is_valid():

            new_announcement = Announcement(type=type,
                                            creator=creator,
                                            animal_species=AnimalSpecies.objects.filter(id__exact=species)[0],
                                            breed=form.cleaned_data['breed'],
                                            gender=form.cleaned_data['gender'],
                                            size=form.cleaned_data['size'],
                                            main_color=form.cleaned_data['main_color'],
                                            face_color=form.cleaned_data['face_color'],
                                            paws_color=form.cleaned_data['paws_color'],
                                            back_color=form.cleaned_data['back_color'],
                                            belly_color=form.cleaned_data['belly_color'],
                                            tail_color=form.cleaned_data['tail_color'],
                                            datetime=form.cleaned_data['datetime'],
                                            lat=request.POST['latitude'],
                                            lng=request.POST['longitude'],
                                            description=form.cleaned_data['description'],
                                            number=form.cleaned_data['number'],
                                            )
            new_announcement.save()

            for file in request.FILES.getlist('image'):
                new_photo = Photo(announcement=new_announcement, image=file)
                new_photo.save()

            return redirect('index')

    else:
        form = AnnouncementCreateForm()

    return render(request, 'announcements/announcement_form.html', {'form': form, 'type': type, 'species': species, 'creator': creator})


def AnnouncementUpdate(request, pk):
    # type = request.GET['type']
    # species = request.GET['species']
    # creator = request.user
    announcement = get_object_or_404(Announcement, id=pk)

    if request.method == 'POST':


        form = AnnouncementCreateForm(request.POST, request.FILES, instance=announcement)
        # form = AnnouncementForm(request.POST, instance=announcement)

        if form.is_valid():

            announcement.breed = form.cleaned_data['breed']
            announcement.gender = form.cleaned_data['gender']
            announcement.size = form.cleaned_data['size']
            announcement.main_color = form.cleaned_data['main_color']
            announcement.face_color = form.cleaned_data['face_color']
            announcement.paws_color = form.cleaned_data['paws_color']
            announcement.back_color = form.cleaned_data['back_color']
            announcement.belly_color = form.cleaned_data['belly_color']
            announcement.tail_color = form.cleaned_data['tail_color']
            announcement.datetime = form.cleaned_data['datetime']
            announcement.lat = request.POST['latitude']
            announcement.lng = request.POST['longitude']
            announcement.description = form.cleaned_data['description']
            announcement.number = form.cleaned_data['number']
            announcement.save()


            # for file in request.FILES.getlist('image'):
            #
            #     new_photo = Photo(announcement=new_announcement, image=file)
            #     new_photo.save()

            return redirect('announcement-detail', pk)
                # ('announcement-create-s3', new_announcement.id)
            # HttpResponseRedirect(reverse('index'))
    else:
        form = AnnouncementCreateForm(instance=announcement)

    # lat =
    # lng =
    return render(request, 'announcements/announcement_update_form.html', {'form': form, 'announcement': announcement})


# def addPhotos(request, announcement_id):
#     if request.method == 'POST':
#         form = PhotoForm(request.POST, request.FILES)
#         if form.is_valid():
#             for file in request.FILES.getlist('photo'):
#                 Photo.objects.create(announcement=announcement_id, image=file)
#             return redirect('announcement-detail', announcement_id)
#     else:
#         form = PhotoForm()
#
#     return render(request, 'add_photos.html', {'form': form})


def AddBookmark(request, pk):
    new_bookmark = BookmarkAnnouncement(user=request.user, announcement=Announcement.objects.get(id__exact=pk))
    new_bookmark.save()
    return redirect('announcement-detail', pk)


class AnnouncementDelete(DeleteView, LoginRequiredMixin):
    model = Announcement
    template_name = 'announcements/announcement_confirm_delete.html'
    success_url = reverse_lazy('announcements-created')
    # permission_required = 'hospWeb.delete_appointment'





class BreedListView(generic.ListView):
    model = Breed


class BreedDetailView(generic.DetailView):
    model = Breed


class BreedCreate(PermissionRequiredMixin, CreateView):
    model = Breed
    fields = '__all__'
    permission_required = 'announcements.add_breed'


class BreedUpdate(PermissionRequiredMixin, UpdateView):
    model = Breed
    fields = '__all__'
    permission_required = 'announcements.change_breed'


class BreedDelete(PermissionRequiredMixin, DeleteView):
    model = Breed
    success_url = reverse_lazy('breeds')
    permission_required = 'announcements.delete_breed'