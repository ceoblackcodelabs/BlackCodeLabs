import { Permissions, webMethod } from "wix-web-module";
import wixData from "wix-data";

const READ_OPTIONS = { consistentRead: true };

function publicApartment(item) {
  return {
    slug: item.slug,
    name: item.name,
    area: item.area,
    addressHint: item.addressHint,
    bedrooms: item.bedrooms,
    sizeSqm: item.sizeSqm,
    floor: item.floor,
    maxGuests: item.maxGuests,
    nightlyKes: item.nightlyKes,
    nightlyUsd: item.nightlyUsd,
    description: item.description,
    seoTitle: item.seoTitle,
    seoDescription: item.seoDescription,
    airbnbUrl: item.airbnbUrl,
    bookingUrl: item.bookingUrl,
    heroImage: item.heroImage,
    heroImageAlt: item.heroImageAlt,
    sortOrder: item.sortOrder
  };
}

export const listApartments = webMethod(Permissions.Anyone, async () => {
  const result = await wixData.query("IndigoApartments")
    .eq("published", true)
    .ascending("sortOrder")
    .limit(100)
    .find(READ_OPTIONS);

  return result.items.map(publicApartment);
});

export const getApartment = webMethod(Permissions.Anyone, async (slug) => {
  if (typeof slug !== "string" || !/^[a-z0-9-]{1,80}$/.test(slug)) {
    throw new Error("A valid apartment slug is required.");
  }

  const result = await wixData.query("IndigoApartments")
    .eq("slug", slug)
    .eq("published", true)
    .limit(1)
    .find(READ_OPTIONS);

  if (result.items.length === 0) {
    throw new Error("Apartment not found.");
  }

  return publicApartment(result.items[0]);
});

export const listFaqs = webMethod(Permissions.Anyone, async (apartmentSlug) => {
  if (typeof apartmentSlug !== "string" || !/^[a-z0-9-]{1,80}$/.test(apartmentSlug)) {
    throw new Error("A valid apartment slug is required.");
  }

  const result = await wixData.query("IndigoFaqs")
    .eq("published", true)
    .ascending("sortOrder")
    .limit(100)
    .find(READ_OPTIONS);

  return result.items
    .filter((item) => !item.apartmentSlug || item.apartmentSlug === apartmentSlug)
    .map(({ question, answer, sortOrder }) => ({ question, answer, sortOrder }));
});

export const listGuidebookPlaces = webMethod(Permissions.Anyone, async (apartmentSlug) => {
  if (typeof apartmentSlug !== "string" || !/^[a-z0-9-]{1,80}$/.test(apartmentSlug)) {
    throw new Error("A valid apartment slug is required.");
  }

  const result = await wixData.query("IndigoGuidebookPlaces")
    .eq("apartmentSlug", apartmentSlug)
    .eq("published", true)
    .ascending("sortOrder")
    .limit(100)
    .find(READ_OPTIONS);

  return result.items.map(({ category, name, distance, description, sortOrder }) => ({
    category,
    name,
    distance,
    description,
    sortOrder
  }));
});

export const listGuidebookCategories = webMethod(Permissions.Anyone, async (apartmentSlug) => {
  if (typeof apartmentSlug !== "string" || !/^[a-z0-9-]{1,80}$/.test(apartmentSlug)) {
    throw new Error("A valid apartment slug is required.");
  }

  const result = await wixData.query("IndigoGuidebookCategories")
    .eq("apartmentSlug", apartmentSlug)
    .eq("published", true)
    .ascending("sortOrder")
    .limit(20)
    .find(READ_OPTIONS);

  return result.items.map(({ category, sortOrder, clientDataPending }) => ({
    category,
    sortOrder,
    clientDataPending
  }));
});

export const listApprovedReviews = webMethod(Permissions.Anyone, async () => {
  const result = await wixData.query("IndigoReviews")
    .eq("published", true)
    .ascending("sortOrder")
    .limit(100)
    .find(READ_OPTIONS);

  return result.items.map(({ quote, author, apartmentSlug, rating, source }) => ({
    quote,
    author,
    apartmentSlug,
    rating,
    source
  }));
});
