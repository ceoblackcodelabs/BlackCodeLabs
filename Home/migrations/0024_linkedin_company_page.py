from django.db import migrations

URL = "https://www.linkedin.com/company/blackcodelabs/"


def add(apps, schema_editor):
    S = apps.get_model("Home", "SiteSettings")
    for s in S.objects.all():
        links = [l for l in (s.profile_links or "").splitlines() if l.strip()]
        if URL not in links:
            links.append(URL)
            s.profile_links = "\n".join(links)
            s.save()


class Migration(migrations.Migration):
    dependencies = [("Home", "0023_portfolio_copy_hide_stack")]
    operations = [migrations.RunPython(add, migrations.RunPython.noop)]
