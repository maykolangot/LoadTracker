from django.db import models
from ClientSide.models import Number

# Create your models here.
class Invoice(models.Model):
    time = models.DateTimeField(auto_now_add=True)
    added_load = models.DecimalField(max_digits=10, decimal_places=2)
    balance = models.DecimalField(max_digits=10, decimal_places=2)
    reference_number = models.CharField(max_length=100)

    def __str__(self):
        return f"Invoice {self.id}"


class Payment(models.Model):
    time = models.DateTimeField(auto_now_add=True)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2)
    balance = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Payment {self.id}"


class Balance(models.Model):
    number = models.ForeignKey(Number, on_delete=models.CASCADE)

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name="invoice_balances"
    )

    payment = models.ForeignKey(
        Payment,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="payment_balances"
    )

    outstanding_balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def save(self, *args, **kwargs):
        self.outstanding_balance = self.invoice.balance
        self.paid_amount = self.payment.paid_amount if self.payment else 0
        self.total = self.outstanding_balance - self.paid_amount
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Balance for {self.number}"

