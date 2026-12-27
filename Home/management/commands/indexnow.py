"""Submit every sitemap URL to IndexNow:  python manage.py indexnow"""
from django.core.management.base import BaseCommand
from django.test import Client

from Home.seo import indexnow_submit
import re


class Command(BaseCommand):
    help = "Ping IndexNow (Bing etc.) with all URLs from the sitemap."

    def handle(self, *a, **o):
        xml = Client(HTTP_HOST="blackcodelab.com").get("/sitemap.xml", secure=True).content.decode()
        urls = re.findall(r"<loc>([^<]+)</loc>", xml)
        self.stdout.write(f"{len(urls)} URLs -> status {indexnow_submit(urls)}")
