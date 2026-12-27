// The code in this file will load on every page of your site
import wixSeoFrontend from 'wix-seo-frontend';
import wixLocationFrontend from 'wix-location-frontend';

// Earlier pages that now have a newer version. The canonical tag tells Google
// to list the newer page.
const NEWER = {
    '/home': '/',
    '/residences-overview': '/apartments',
    '/oak-classic-residency': '/oak-classic',
    '/neptune-residency': '/neptune',
    '/copy-of-oak-classic-residency': '/astoria',
    '/testimanials': '/reviews',
    '/about-1': '/about',
    '/english-privacy-policy': '/privacy',
    '/accessibility-statement': '/accessibility',
    '/book-now': '/book'
};

// Earlier pages that now send visitors to the newer page. /book-now and
// /testimanials must not be listed: the newer pages load them.
const MOVED = ['/home', '/residences-overview', '/oak-classic-residency', '/neptune-residency',
    '/copy-of-oak-classic-residency', '/about-1', '/english-privacy-policy', '/inquiry-services-page', '/accessibility-statement'];
NEWER['/inquiry-services-page'] = '/contact-us';

// Preview image shown when a page is shared (WhatsApp, Facebook, Google)
const MEDIA = 'https://static.wixstatic.com/media/';
const SHARE = {
    "/": "1f9eb7_785d2f1468de4c208332e81e2d6f7141~mv2.jpg",
    "/apartments": "1f9eb7_2f429d81a6e948248c2b147828eb1f04~mv2.jpg",
    "/oak-classic": "1f9eb7_94dfcb3c4db24ef7bc579051be0561d7~mv2.jpg",
    "/neptune": "1f9eb7_f7cb74cfbd69430db261c04d23dcff3e~mv2.jpeg",
    "/astoria": "1f9eb7_c1ed4422c38e46e58a50216cf38712ba~mv2.jpg",
    "/city-oasis": "1f9eb7_64c842e733914d24947d0ed6df3ff5b9~mv2.jpg",
    "/guidebooks": "1f9eb7_3f7a9b94791c429db11d7060fddbea79~mv2.jpg",
    "/corporate-stays": "1f9eb7_66bb74674a7e49fe8286d096cfb75225~mv2.jpg",
    "/reviews": "1f9eb7_2bcf725f729f488e901079fe4fe31770~mv2.jpg",
    "/about": "1f9eb7_8528ff33b44a46c9bc25d47ea788c922~mv2.jpg",
    "/contact-us": "1f9eb7_60f24dac73c9471daf7e34aaaf449ed0~mv2.jpg",
    "/book": "1f9eb7_43cab18188874c7789a27fff65f650f8~mv2.jpg",
    "/privacy": "1f9eb7_4a443cca59dd42138f9a7131c4c1c984~mv2.jpg",
    "/accessibility": "1f9eb7_4a443cca59dd42138f9a7131c4c1c984~mv2.jpg"
};

const PHONES = ['+254718998888', '+254738998888'];
const APARTMENTS = {
    '/oak-classic': { name: 'Oak Classic Residency', area: 'Kilimani', bedrooms: 3, size: 120, text: 'Furnished three-bedroom serviced apartment in Kilimani, Nairobi, for short stays, long stays and business trips.' },
    '/neptune': { name: 'Neptune Residency', area: 'Lavington', bedrooms: 2, size: 95, text: 'Furnished two-bedroom serviced apartment in Lavington, Nairobi, for short stays, long stays and business trips.' },
    '/astoria': { name: 'Astoria Residency', area: 'Lavington', bedrooms: 2, size: 120, text: 'Furnished two-bedroom serviced apartment in Lavington, Nairobi, with a pool, gym and parking.' },
    '/city-oasis': { name: 'City Oasis Residency', area: 'Lavington', bedrooms: 1, size: 55, text: 'Furnished one-bedroom serviced apartment in Lavington, Nairobi.' }
};

$w.onReady(function () {
    const path = '/' + wixLocationFrontend.path.join('/');
    const base = wixLocationFrontend.baseUrl.replace(/\/$/, '');
    const jobs = [];

    const newer = NEWER[path];
    if (newer && MOVED.indexOf(path) !== -1) {
        wixLocationFrontend.to(newer);
        return Promise.resolve();
    }
    if (newer) {
        jobs.push(wixSeoFrontend.setLinks([{ rel: 'canonical', href: base + newer }]));
    }

    const share = SHARE[path];
    if (share) {
        jobs.push(wixSeoFrontend.setMetaTags([
            { property: 'og:image', content: MEDIA + share },
            { name: 'twitter:image', content: MEDIA + share }
        ]));
    }

    const apartment = APARTMENTS[path];
    if (apartment) {
        jobs.push(wixSeoFrontend.setStructuredData([{
            '@context': 'https://schema.org',
            '@type': 'Apartment',
            name: apartment.name,
            description: apartment.text,
            url: base + path,
            image: MEDIA + SHARE[path],
            numberOfBedrooms: apartment.bedrooms,
            floorSize: { '@type': 'QuantitativeValue', value: apartment.size, unitCode: 'MTK' },
            telephone: PHONES,
            address: { '@type': 'PostalAddress', addressLocality: 'Nairobi', addressRegion: apartment.area, addressCountry: 'KE' },
            containedInPlace: { '@type': 'LodgingBusiness', name: 'Indigo Luxury Residences', url: base + '/', telephone: PHONES }
        }]));
    }

    return Promise.all(jobs);
});
