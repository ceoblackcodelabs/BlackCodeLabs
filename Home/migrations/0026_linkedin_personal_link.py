from django.db import migrations

NEW = "https://www.linkedin.com/in/odhiambo-churchill-aa13a6282/"


def add(apps, schema_editor):
    S = apps.get_model("Home", "SiteSettings")
    for s in S.objects.all():
        links = [l for l in (s.profile_links or "").splitlines() if l.strip()]
        if NEW not in links:
            links.append(NEW)
            s.profile_links = "\n".join(links)
            s.save()


class Migration(migrations.Migration):
    dependencies = [("Home", "0025_linkedin_company_link")]
    operations = [migrations.RunPython(add, migrations.RunPython.noop)]
