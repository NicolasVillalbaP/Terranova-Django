from django.db import models

class Product(models.Model):
    TYPE_CHOICES = [
        ('ganado', 'Ganado'),
        ('finca', 'Finca'),
        ('terreno', 'Terreno'),
    ]

    name = models.CharField(max_length=255)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    location = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    image_url = models.CharField(max_length=500, blank=True, null=True)

    # Ganado
    age = models.IntegerField(blank=True, null=True)
    weight = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    gender = models.CharField(max_length=20, blank=True, null=True)
    breed = models.CharField(max_length=100, blank=True, null=True)
    health_status = models.CharField(max_length=200, blank=True, null=True)

    # Finca
    area_hectares = models.IntegerField(blank=True, null=True)
    has_water = models.BooleanField(blank=True, null=True)
    has_electricity = models.BooleanField(blank=True, null=True)
    rooms = models.IntegerField(blank=True, null=True)
    terrain_type = models.CharField(max_length=50, blank=True, null=True)

    # Terreno
    land_area = models.IntegerField(blank=True, null=True)  # en m2 o ha según prefieras
    land_type = models.CharField(max_length=50, blank=True, null=True)
    allowed_use = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.type})"


class Appointment(models.Model):
    # Guardamos el username (porque usas usuarios hardcodeados en sesión)
    username = models.CharField(max_length=150)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    note = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, default='Pendiente')  # Pendiente / Confirmada / Cancelada

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cita #{self.id} - {self.product.name} - {self.username}"


class Payment(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    method = models.CharField(max_length=50)  # e.g., Nequi, Bank transfer, Efectivo
    reference = models.CharField(max_length=200, blank=True, null=True)
    status = models.CharField(max_length=20, default='Completado')  # Completado / Fallido
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pago #{self.id} - {self.appointment} - {self.amount}"
