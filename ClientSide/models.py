from django.db import models

# For Locations:

class Province(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Municipality(models.Model):
    province = models.ForeignKey(Province, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name}, {self.province.name}"


class Barangay(models.Model):
    municipality = models.ForeignKey(Municipality, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name}, {self.municipality.name}"


class SpecialPlace(models.Model):
    barangay = models.ForeignKey(Barangay, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name} ({self.barangay.name})"
    

from django.conf import settings

class Client(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='clients'
    )

    name = models.CharField(max_length=255)
    trade_name = models.CharField(max_length=255, blank=True, null=True)
    contact_number = models.CharField(max_length=20)
    province = models.ForeignKey(Province, on_delete=models.SET_NULL, null=True)
    municipality = models.ForeignKey(Municipality, on_delete=models.SET_NULL, null=True)
    barangay = models.ForeignKey(Barangay, on_delete=models.SET_NULL, null=True)
    special_place = models.CharField(max_length=255, blank=True, null=True)
    application_date = models.DateField()

    def __str__(self):
        return self.name




class Handler(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="handlers")
    handler_name = models.CharField(max_length=255)
    contact_number = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.handler_name} ({self.client.name})"


class CollectionDay(models.Model):
    DAY_CHOICES = [
        ("Mon", "Monday"),
        ("Tue", "Tuesday"),
        ("Wed", "Wednesday"),
        ("Thu", "Thursday"),
        ("Fri", "Friday"),
        ("Sat", "Saturday"),
        ("Sun", "Sunday"),
    ]
    day = models.CharField(max_length=3, choices=DAY_CHOICES, unique=True)

    def __str__(self):
        return dict(self.DAY_CHOICES).get(self.day, self.day)



class Operator(models.Model):
    operator_name = models.CharField(max_length=255)
    starting_number = models.TextField(
        help_text="Comma-separated list of starting numbers (e.g. 0912, 0913, 0920)"
    )

    logo = models.ImageField(
        upload_to='Operator_Logo/',
        blank=True,
        null=True,
        help_text="Upload the operator's logo"
    )

    def get_starting_numbers(self):
        """Return list of prefixes"""
        return [s.strip() for s in self.starting_number.split(",")]

    def __str__(self):
        return self.operator_name


class Number(models.Model):

    SIM_STATUS_CHOICES = [
        ("Active", "Active"),
        ("Inactive", "Inactive"),
        ("Disabled", "Disabled"),
    ]

    number = models.CharField(max_length=20, unique=True)
    operator = models.ForeignKey(Operator, on_delete=models.SET_NULL, null=True)
    sim_status = models.CharField(max_length=10, choices=SIM_STATUS_CHOICES, default="Active")

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="numbers")
    handler = models.ForeignKey(Handler, on_delete=models.SET_NULL, null=True, blank=True)
    
    application_date = models.DateField()
    collection_day = models.ForeignKey(CollectionDay, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.number} ({self.sim_status})"