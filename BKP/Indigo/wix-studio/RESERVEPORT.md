# Reserveport integration gate

## Finding from the supplied audit screenshot

The Wix booking page attempts a browser request to:

```text
https://pms.reserveport.com/api/propertydetails
```

The browser blocks the request because the response to its CORS preflight does not include `Access-Control-Allow-Origin`. The error is from Reserveport's response, not a missing Wix page element. Client-side JavaScript cannot safely or legitimately add the required response header.

## Required vendor confirmation

Ask Reserveport support for:

1. The supported Wix Studio booking app, embed code, or hosted booking URL for Indigo's property.
2. If the API is intended for browser use, the exact production and preview origins that they can allow, the required HTTP methods/headers, and the property identifier.
3. If browser use is not supported, the server-to-server API documentation, authentication method, request/response schemas, rate limits, and test credentials.
4. A sandbox listing and test payment path, including any existing deposit/payment configuration that must be preserved.

Share only the exact Wix origins with Reserveport support. Do not put an API key in page code, CMS fields readable by visitors, or an HTML embed.

## Integration order

1. Prefer the Reserveport-supported Wix app or a hosted booking page. This preserves Reserveport's availability, reservation, and payment behavior.
2. If the vendor explicitly supports browser API access, have Reserveport allow the published site origin and the Wix preview origin, then retest the preflight request.
3. If the vendor supports server-to-server access only, implement a narrowly scoped Velo backend adapter after receiving the API contract. Store credentials in Wix Secrets Manager, fix the upstream host/path in backend code, validate the vendor response, and return only public availability/quote fields. Do not expose a generic URL proxy.
4. Keep a visible WhatsApp/phone fallback until the Reserveport flow passes end-to-end testing.

## Release checks

- Availability shown by the widget matches the Reserveport property calendar.
- Selecting dates and guests produces the expected price, currency, fees, and discount.
- Booking creation and payment confirmation work in the vendor sandbox.
- Test an unavailable date, a failed payment, browser back/refresh, and a small mobile viewport.
- Confirm with Ruth that test reservations have not changed live inventory.
- Remove any old broken embed only after the replacement is verified on staging. Do not claim bookings or payments work until these checks pass.

