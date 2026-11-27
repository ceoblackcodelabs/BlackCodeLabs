#!/usr/bin/env python3
"""Maintainer script (optional): turn the original photos in content_export/images into the optimised
WebP + JPEG files used by the site, with descriptive names and alt text. Writes assets/img and
tools/images.json. Requires Pillow. The site itself never needs this script."""
import os, json, glob
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
SRC = os.path.join(SITE, 'content_export/images')
OUT = os.path.join(SITE, 'assets/img')

MAP = {  # original id fragment: (new name, alt text)
 'd378da54': ('glacier-lagoon-sunset', 'Icebergs floating in Jökulsárlón glacier lagoon under a sunset sky'),
 'c827f51d': ('glacier-ice', 'Blue glacier ice and snow-covered mountains in South Iceland'),
 'fbf8d245': ('south-coast-sunset', 'Orange sunset over the Icelandic coastline on a private tour'),
 'd1ca9127': ('northern-lights', 'Green northern lights over the Icelandic countryside at night'),
 '1a4661f8': ('winter-sightseeing', 'Traveller enjoying winter scenery on a private sightseeing tour'),
 '673fc680': ('gullfoss', 'Gullfoss waterfall plunging into the Hvítá canyon'),
 '617c6683': ('thingvellir', 'Walking path between the rock walls of Þingvellir National Park'),
 'cd11782d': ('geysir', 'Strokkur geyser erupting in the Geysir geothermal area'),
 'e7a03a39': ('blue-lagoon', 'Milky-blue water and lava rocks at the Blue Lagoon'),
 '5a7f0f5f': ('blue-lagoon-bathing', 'Guest relaxing in the warm water of the Blue Lagoon'),
 'dd524b15': ('blue-lagoon-panorama', 'Panorama of the Blue Lagoon with steam rising from the water'),
 'b69a9cbd': ('blue-lagoon-sign', 'Blue Lagoon entrance sign in the lava field'),
 '5687ed4b': ('womens-tour-group', 'A women’s private tour group at the Blue Lagoon entrance'),
 '1d878890': ('womens-tour-coast', 'Two women enjoying the view on a women’s private tour'),
 '918d16c6': ('womens-tour-sunset', 'Women’s private tour group on a boardwalk at sunset'),
 '904a1266': ('womens-tour-golden-circle', 'Women’s private tour group on the Golden Circle'),
 '76cd25ef': ('cruise-port', 'Cruise ship docked at the port in Reykjavík'),
 '4680a43e': ('cruise-ship', 'Large cruise ship arriving in Iceland'),
 'a2addd02': ('cruise-ships-harbour', 'Cruise ships in the harbour in Reykjavík'),
 'c5fcc26b': ('whale-watching', 'Humpback whale surfacing beside a whale watching boat'),
 '7638d7db': ('whale-breach', 'Whale breaching in Faxaflói bay near Reykjavík'),
 '3810cd73': ('whale-boat', 'Whale watching boat leaving Reykjavík harbour'),
 'eb213317': ('yacht', 'Private yacht cruising off the coast of Reykjavík'),
 'b7fe4b51': ('sky-lagoon', 'Infinity edge of Sky Lagoon overlooking the ocean'),
 'e9ec55a6': ('fontana', 'Geothermal pools at Fontana spa by Lake Laugarvatn'),
 '0f171ed8': ('krauma', 'Krauma geothermal baths beside Deildartunguhver hot spring'),
 '79d2baba': ('secret-lagoon', 'Steaming water at the Secret Lagoon in Flúðir'),
 'ad6376b0': ('pool-countryside', 'Outdoor swimming pool in an Icelandic town'),
 'f3e7fff0': ('pools-reykjavik', 'Outdoor swimming pool with hot tubs in the Reykjavík area'),
 '9eb87494': ('pools-iceland', 'Swimming pool and hot tubs in Iceland'),
 '3fa1c37f': ('vehicle-mercedes-vito', 'Black Mercedes-Benz Vito used for private tours and transfers'),
 '34d2b1e0': ('vehicle-toyota-proace', 'Toyota Proace seven-seat van for private transfers'),
 '26a6a405': ('vehicle-interior', 'Leather seats inside the private tour vehicle'),
 '83f3d980': ('vehicle-interior-wide', 'Spacious passenger seating inside the private vehicle'),
 '88518323': ('child-seats', 'Child car seat and booster seat available free of charge'),
 '8f688346': ('airport-arrivals', 'Traveller watching a plane take off from the airport window'),
 '78969c13': ('founders', 'Ruth and Kristófer, founders of Travel Service Iceland'),
 '122b5a00': ('founders-landscape', 'Ruth and Kristófer in the Icelandic countryside'),
 'd7936fab': ('ruth', 'Ruth Nadala Pétursdóttir Alexandersson, founder of Travel Service Iceland'),
 '9f4ed27a': ('kristofer', 'Kristófer Alexandersson, co-founder of Travel Service Iceland'),
 'b4c3a970': ('founders-hot-spring', 'Ruth and Kristófer soaking in a geothermal bath'),
 'e79b1abc': ('founders-blue-lagoon', 'Ruth and Kristófer relaxing together at the Blue Lagoon'),
 'b72b52b8': ('licence-badge', 'Icelandic Tourist Board authorised day tour provider badge, licence 2026-032'),
}

def main():
    os.makedirs(OUT, exist_ok=True)
    meta = {}
    for frag, (name, alt) in MAP.items():
        f = glob.glob(os.path.join(SRC, '*%s*' % frag))[0]
        im = ImageOps.exif_transpose(Image.open(f)).convert('RGB')
        w, h = im.size
        # never upscale: small originals keep their own width under the same file names
        for tag, W, ext, q in (('800', min(800, w), 'webp', 72), ('1600', min(1600, w), 'webp', 74), ('1200', min(1200, w), 'jpg', 76)):
            r = im.resize((W, round(h * W / w)), Image.LANCZOS) if W != w else im
            p = os.path.join(OUT, '%s-%s.%s' % (name, tag, ext))
            if ext == 'webp':
                r.save(p, 'WEBP', quality=q, method=4)
            else:
                r.save(p, 'JPEG', quality=q, optimize=True, progressive=True)
        big = Image.open(os.path.join(OUT, '%s-1600.webp' % name)).size
        meta[name] = {'alt': alt, 'w': big[0], 'h': big[1], 'src': os.path.basename(f)}
    # logo + favicon (white background removed)
    lg = Image.open(glob.glob(os.path.join(SRC, '*6b65213a*'))[0]).convert('RGBA')
    px = lg.load()
    for y in range(lg.height):
        for x in range(lg.width):
            r, g, b, a = px[x, y]
            if min(r, g, b) > 238: px[x, y] = (r, g, b, 0)
    lg = lg.crop(lg.getbbox()); lg.thumbnail((160, 220)); lg.save(os.path.join(OUT, 'logo.png'))
    fav = Image.new('RGBA', (64, 64), (0, 0, 0, 0)); f2 = lg.copy(); f2.thumbnail((60, 60)); fav.paste(f2, ((64 - f2.width) // 2, (64 - f2.height) // 2), f2)
    fav.save(os.path.join(OUT, 'favicon.png'))
    json.dump(meta, open(os.path.join(HERE, 'images.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(meta), 'photos')

if __name__ == '__main__':
    main()
