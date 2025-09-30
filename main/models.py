# main/models.py
from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=200, verbose_name="Назва")
    head = models.CharField(max_length=200, verbose_name="Завідувач кафедри")

    def __str__(self):
        return self.name

class Program(models.Model):
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='programs',
        verbose_name="Випускова кафедра"
    )
    name = models.CharField(max_length=200, verbose_name="Назва")
    code = models.CharField(max_length=50, verbose_name="Код")
    description = models.TextField(verbose_name="Опис")
    coordinator_name = models.CharField(max_length=200, verbose_name="Ім'я координатора", blank=True, null=True)
    coordinator_contact = models.CharField(max_length=200, verbose_name="Контакт координатора", blank=True, null=True)
    disciplines = models.TextField(verbose_name="Список дисциплін", blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.code})"

    def short_description(self):
        return ' '.join(self.description.split()[:50]) + '...'

class Lecturer(models.Model):
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='lecturers',
        verbose_name="Кафедра"
    )
    name = models.CharField(max_length=200, verbose_name="Ім'я")
    position = models.CharField(max_length=100, verbose_name="Посада")
    degree = models.CharField(max_length=100, verbose_name="Ступінь")

    def __str__(self):
        return f"{self.name} - {self.position}"

class HomePageContent(models.Model):
    text = models.TextField(verbose_name="Текст головної сторінки")

    def __str__(self):
        return "Текст головної сторінки"

    class Meta:
        verbose_name = "Текст головної сторінки"
        verbose_name_plural = "Текст головної сторінки"