from django.db import migrations


def lowercase_links(apps, schema_editor):
    Post = apps.get_model("Blogs", "Post")
    for post in Post.objects.filter(body__contains="/Blogs/"):
        post.body = post.body.replace('href="/Blogs/', 'href="/blogs/')
        post.save(update_fields=["body"])


class Migration(migrations.Migration):
    dependencies = [("Blogs", "0006_alter_post_niche_alter_post_service")]
    operations = [migrations.RunPython(lowercase_links, migrations.RunPython.noop)]
