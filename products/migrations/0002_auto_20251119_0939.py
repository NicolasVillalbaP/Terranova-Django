from django.db import migrations

def create_initial_products(apps, schema_editor):
    Product = apps.get_model('products', 'Product')
    products = [
        # GANADO 1
        {
            "name": "Vaca Holstein Premium",
            "type": "ganado",
            "price": 4500000.00,
            "location": "Villavicencio, Meta",
            "description": "Vaca lechera de alta producción. Ideal para ordeño comercial.",
            "image_url": "products/ganado1.jpg",
            "age": 4,
            "weight": 520.0,
            "gender": "Hembra",
            "breed": "Holstein",
            "health_status": "Vacunada, desparasitada",
        },
        # GANADO 2
        {
            "name": "Cerdo Pietrain",
            "type": "ganado",
            "price": 1200000.00,
            "location": "Montelíbano, Córdoba",
            "description": "Cerdo de raza Pietrain, para cría y engorde.",
            "image_url": "products/ganado2.jpg",
            "age": 2,
            "weight": 120.5,
            "gender": "Macho",
            "breed": "Pietrain",
            "health_status": "Buen estado",
        },

        # FINCA 1
        {
            "name": "Finca La Esperanza",
            "type": "finca",
            "price": 250000000.00,
            "location": "San Martín, Meta",
            "description": "Finca con 20 ha, agua por pozo, establo y casa principal.",
            "image_url": "products/finca1.jpg",
            "area_hectares": 20,
            "has_water": True,
            "has_electricity": True,
            "rooms": 3,
            "terrain_type": "Plano",
        },
        # FINCA 2
        {
            "name": "Finca El Retiro",
            "type": "finca",
            "price": 320000000.00,
            "location": "Rionegro, Antioquia",
            "description": "Finca de 15 ha, ideal para turismo rural y ganadería.",
            "image_url": "products/finca2.jpg",
            "area_hectares": 15,
            "has_water": True,
            "has_electricity": True,
            "rooms": 4,
            "terrain_type": "Montañoso",
        },

        # TERRENO 1
        {
            "name": "Terreno Agrícola El Prado",
            "type": "terreno",
            "price": 95000000.00,
            "location": "Montería, Córdoba",
            "description": "Terreno agrícola, 10 ha, suelo fértil.",
            "image_url": "products/terreno1.jpg",
            "land_area": 100000,  # m2 (10 ha)
            "land_type": "Agrícola",
            "allowed_use": "Cultivo y ganadería",
        },
        # TERRENO 2
        {
            "name": "Lote Urbano Campestre",
            "type": "terreno",
            "price": 120000000.00,
            "location": "Girardot, Cundinamarca",
            "description": "Lote para construcción de vivienda campestre.",
            "image_url": "products/terreno2.jpg",
            "land_area": 500,  # m2
            "land_type": "Residencial",
            "allowed_use": "Construcción",
        },
    ]
    for p in products:
        Product.objects.create(**p)

def delete_initial_products(apps, schema_editor):
    Product = apps.get_model('products', 'Product')
    Product.objects.all().delete()

class Migration(migrations.Migration):
    dependencies = [
        ('products', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_initial_products, delete_initial_products),
    ]
