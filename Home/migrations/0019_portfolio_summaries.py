from django.db import migrations

# (slug, current short text, fuller text). Only rows that still hold the short text are changed.
UPDATES = [
    ("topnotch-tints", "A website for Tint shop",
     "A business website for Topnotch Tints, a window tinting shop, presenting its services and making it easy for customers to get in touch."),
    ("marisol-estates", "Real estate management System",
     "A real estate management system for Marisol Estates to manage its property portfolio and daily operations in one place."),
    ("team-and-fix", "Cleaning Solutions for Homes & Industries website",
     "A website for Team and Fix presenting its cleaning services for homes and industries and making it simple to request a quote."),
    ("bhealthy-ecommerce", "A Halal-certified sports nutrition and beauty products storefront.",
     "An online store for BHealthy selling Halal-certified sports nutrition and beauty products, with a browsable catalogue and easy ordering."),
]


def fuller_summaries(apps, schema_editor):
    Project = apps.get_model("Home", "PortfolioProject")
    for slug, old, new in UPDATES:
        Project.objects.filter(slug=slug, summary=old).update(summary=new)


class Migration(migrations.Migration):
    dependencies = [("Home", "0018_seo_fields")]
    operations = [migrations.RunPython(fuller_summaries, migrations.RunPython.noop)]
