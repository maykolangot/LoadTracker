from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Invoice, Payment, Balance

@receiver(post_save, sender=Invoice)
def update_balance_from_invoice(sender, instance, **kwargs):
    balances = Balance.objects.filter(invoice=instance)
    for b in balances:
        b.save()  # triggers recalculation automatically

@receiver(post_save, sender=Payment)
def update_balance_from_payment(sender, instance, **kwargs):
    balances = Balance.objects.filter(payment=instance)
    for b in balances:
        b.save()
