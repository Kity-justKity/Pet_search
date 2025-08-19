from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

class AnimalSpecies(models.Model):
    name = models.CharField(max_length=30, help_text='Введите ')

    def __str__(self):
        return self.name

        # return str(self.name)

class Breed(models.Model):
    animal_species = models.ForeignKey(AnimalSpecies, on_delete=models.PROTECT)
    name = models.CharField(max_length=50, help_text='Введите ')

    def __str__(self):
        return str(self.animal_species) + " - " + str(self.name)


# ANIMAL_SPECIES_CHOICES = (
#         ('d', 'Dog'),
#         ('c', 'Cat'),
#         ('o', 'Other'),
#     )


class Announcement(models.Model):
    ANNOUNCEMENT_TYPE = (
        ('П', 'Потеряно'),
        ('Н', 'Найдено'),
    )
    type = models.CharField(max_length=1, choices=ANNOUNCEMENT_TYPE, help_text='')

    creator = models.ForeignKey(User, on_delete=models.PROTECT)

    animal_species = models.ForeignKey(AnimalSpecies, on_delete=models.PROTECT)

    breed = models.ForeignKey(Breed, on_delete=models.PROTECT)

    GENDER_CHOICES = (
        ('М', 'Самец'),
        ('Ж', 'Самка'),
        ('Н', 'Неизвестно'),
    )
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, help_text='')

    SIZE_CHOICES = (
        ('Б', 'Большой'),
        ('С', 'Средний'),
        ('М', 'Маленький'),
    )
    size = models.CharField(max_length=1, choices=SIZE_CHOICES, help_text='', null=True, blank=True)

    COLOR_CHOICES = (
        ('Б', 'Белый'),
        ('Ч', 'Черный'),
        ('К', 'Коричневый'),
        ('С', 'Серый'),
        ('Р', 'Рыжий'),
    )

    main_color = models.CharField(max_length=1, choices=COLOR_CHOICES, help_text='')
    face_color = models.CharField(max_length=1, choices=COLOR_CHOICES, help_text='', null=True, blank=True)
    paws_color = models.CharField(max_length=1, choices=COLOR_CHOICES, help_text='', null=True, blank=True)
    back_color = models.CharField(max_length=1, choices=COLOR_CHOICES, help_text='', null=True, blank=True)
    belly_color = models.CharField(max_length=1, choices=COLOR_CHOICES, help_text='', null=True, blank=True)
    tail_color = models.CharField(max_length=1, choices=COLOR_CHOICES, help_text='', null=True, blank=True)

    datetime = models.DateTimeField(help_text='')
    lat = models.DecimalField(max_digits=8, decimal_places=6)
    lng = models.DecimalField(max_digits=9, decimal_places=6)
    description = models.CharField(max_length=600, help_text='Введите ')
    number = models.DecimalField(max_digits=11, decimal_places=0)

    def __str__(self):
        return str(self.id) + " - " + str(self.type) + " - " + str(self.breed)

    def get_absolute_url(self):
        return reverse('announcement-detail', args=[str(self.id)])


class Photo(models.Model):
    announcement = models.ForeignKey(Announcement, on_delete=models.CASCADE)
    image = models.ImageField()

    def __str__(self):
        return str(self.id) + " фото; объявление " + str(self.announcement)


class BookmarkAnnouncement(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    announcement = models.ForeignKey(Announcement, on_delete=models.CASCADE)
