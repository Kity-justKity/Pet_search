from django import forms
from django.forms import ModelForm
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.forms import DateTimeInput


from .models import AnimalSpecies, Breed, Announcement, Photo, BookmarkAnnouncement


class ChooseBreedForm(ModelForm):
    class Meta:
        model = Announcement
        fields = ['breed',]



# class AnnouncementCreateForm(ModelForm):
#     class Meta:
#         model = Announcement
#         exclude = ['type', 'creator', 'animal_species', 'lat', 'lng']
#
#         labels = {'breed': 'порода', 'gender': 'пол', 'size': 'размер', 'main_color': 'основной цвет',
#                   'face_color': 'дополнительный цвет мордочки (если имеется)',
#                   'paws_color': 'дополнительный цвет лап (если имеется)',
#                   'back_color': 'дополнительный цвет спины (если имеется)',
#                   'belly_color': 'дополнительный цвет живота (если имеется)',
#                   'tail_color': 'дополнительный цвет хвоста (если имеется)',
#                   'datetime': 'время, когда животное пропало / было найдено',
#                   'description': 'описание',
#                   'number': 'номер телефона'}
#         # widgets = {'type': forms.HiddenInput(),
#         #            'creator': forms.HiddenInput(),
#         #            'animal_species': forms.HiddenInput()}
#
#     datetime = forms.DateTimeField(
#         widget=DateTimeInput(attrs={'type': 'datetime-local'}),
#         input_formats=['%Y-%m-%dT%H:%M'],
#         label='время, когда животное пропало / было найдено'
#     )
#
#     # def __init__(self, type, creator, animal_species, *args, **kwargs):
#     #     super().__init__(*args, **kwargs)
#     #     self.fields["type"] = type
#     #
#     #     self.fields["creator"] = creator
#     #
#     #     self.fields["animal_species"] = animal_species


# class PhotoForm(forms.ModelForm):
#     class Meta:
#         model = Photo
#         fields = '__all__'
#
#     # image = forms.FileField(label='Фотографии', widget=forms.ClearableFileInput(attrs={'multiple': True}))
#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         # Add the `multiple` attribute to allow selecting multiple files
#         self.fields["image"].widget.attrs.update({"multiple": "true"})

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class AnnouncementCreateForm(ModelForm):
    class Meta:
        model = Announcement
        exclude = ['type', 'creator', 'animal_species', 'lat', 'lng']

        labels = {'breed': 'порода', 'gender': 'пол', 'size': 'размер', 'main_color': 'основной цвет',
                  'face_color': 'дополнительный цвет мордочки (если имеется)',
                  'paws_color': 'дополнительный цвет лап (если имеется)',
                  'back_color': 'дополнительный цвет спины (если имеется)',
                  'belly_color': 'дополнительный цвет живота (если имеется)',
                  'tail_color': 'дополнительный цвет хвоста (если имеется)',
                  'datetime': 'время, когда животное пропало / было найдено',
                  'description': 'описание',
                  'number': 'номер телефона'}
        # widgets = {'type': forms.HiddenInput(),
        #            'creator': forms.HiddenInput(),
        #            'animal_species': forms.HiddenInput()}

    datetime = forms.DateTimeField(
        widget=DateTimeInput(attrs={'type': 'datetime-local'}),
        input_formats=['%Y-%m-%dT%H:%M'],
        label='время, когда животное пропало / было найдено'
    )

    image = forms.ImageField(label='Фотографии', required=False)
    # required = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["image"].widget.attrs.update({"multiple": "true"})


class AnnouncementSearchForm(forms.Form):
    animal_species = forms.ModelChoiceField(
        queryset=AnimalSpecies.objects.all(),
        required=False,
    )
    breed = forms.ModelChoiceField(
        queryset=Breed.objects.all(),
        required=False,
    )
    gender = forms.ChoiceField(
        choices=[('', 'Все')] + list(Announcement.GENDER_CHOICES),
        required=False,
    )
    size = forms.ChoiceField(
        choices=[('', 'Все')] + list(Announcement.SIZE_CHOICES),
        required=False,
    )
    main_color = forms.ChoiceField(
        choices=[('', 'Все')] + list(Announcement.COLOR_CHOICES),
        required=False,
    )
    face_color = forms.ChoiceField(
        choices=[('', 'Все')] + list(Announcement.COLOR_CHOICES),
        required=False,
    )
    paws_color = forms.ChoiceField(
        choices=[('', 'Все')] + list(Announcement.COLOR_CHOICES),
        required=False,
    )
    back_color = forms.ChoiceField(
        choices=[('', 'Все')] + list(Announcement.COLOR_CHOICES),
        required=False,
    )
    belly_color = forms.ChoiceField(
        choices=[('', 'Все')] + list(Announcement.COLOR_CHOICES),
        required=False,
    )
    tail_color = forms.ChoiceField(
        choices=[('', 'Все')] + list(Announcement.COLOR_CHOICES),
        required=False,
    )
    datetime_from = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
    )
    datetime_to = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
    )
    # lat = forms.DecimalField(required=False, decimal_places=6, max_digits=8)
    # lng = forms.DecimalField(required=False, decimal_places=6, max_digits=9)
