from django.db import migrations

OLD = "CVeAWbmwdPZoEBI"      # this link opens the TuHame listing, not BlackCodeLabs
NEW = "CUaZxLkWdEShEAE"
CID = "11620540579477494086"


def fix(apps, schema_editor):
    S = apps.get_model("Home", "SiteSettings")
    for s in S.objects.all():
        s.map_url = f"https://www.google.com/maps?cid={CID}"
        s.google_reviews = f"https://g.page/r/{NEW}/review"
        keep = [l for l in (s.profile_links or "").splitlines() if OLD not in l and "7563360926588043351" not in l]
        for u in (f"https://g.page/r/{NEW}", f"https://www.google.com/maps?cid={CID}"):
            if u not in keep:
                keep.append(u)
        s.profile_links = "\n".join(keep)
        s.save()


class Migration(migrations.Migration):
    dependencies = [("Home", "0021_hours_24h")]
    operations = [migrations.RunPython(fix, migrations.RunPython.noop)]
