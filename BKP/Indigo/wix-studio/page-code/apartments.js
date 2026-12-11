import { listApartments } from "backend/public-content.web";

$w.onReady(async () => {
  const repeater = $w("#apartmentRepeater");
  const errorMessage = $w("#apartmentLoadError");
  errorMessage.hide();

  try {
    const apartments = await listApartments();
    repeater.onItemReady(($item, apartment) => {
      $item("#apartmentName").text = apartment.name;
      $item("#apartmentArea").text = apartment.area;
      $item("#apartmentFacts").text = `${apartment.bedrooms} bedrooms · ${apartment.sizeSqm} m²`;
      $item("#apartmentDescription").text = apartment.description;
      $item("#apartmentImage").alt = apartment.heroImageAlt || apartment.name;

      if (apartment.heroImage) {
        $item("#apartmentImage").src = apartment.heroImage;
      }

      $item("#apartmentDetails").link = `/apartments/${apartment.slug}`;
    });
    repeater.data = apartments;
  } catch (error) {
    console.error("Could not load published Indigo apartments.", error);
    errorMessage.show();
  }
});
