import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

PLACES_SEARCH_URL = "https://places.googleapis.com/v1/places:searchText"
FIELD_MASK = ",".join([
    "places.id",
    "places.displayName",
    "places.formattedAddress",
    "places.websiteUri",
    "places.nationalPhoneNumber",
    "places.rating",
    "places.googleMapsUri",
])


class PlacesAPIError(Exception):
    pass


def search_local_businesses(query, page_size=20):
    """Fetch live Google Places results. Do not persist Google Places content."""
    api_key = os.getenv("GOOGLE_MAPS_API_KEY", "").strip()
    if not api_key:
        raise PlacesAPIError("Google Places is not configured. Add GOOGLE_MAPS_API_KEY to your environment.")

    payload = json.dumps({"textQuery": query, "pageSize": min(max(int(page_size), 1), 20)}).encode("utf-8")
    request = Request(
        PLACES_SEARCH_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "X-Goog-Api-Key": api_key,
            "X-Goog-FieldMask": FIELD_MASK,
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=20) as response:
            data = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        try:
            detail = json.loads(detail).get("error", {}).get("message", detail)
        except (ValueError, AttributeError):
            pass
        raise PlacesAPIError(f"Google Places API returned {exc.code}: {detail}") from exc
    except URLError as exc:
        raise PlacesAPIError(f"Could not connect to Google Places: {exc.reason}") from exc
    except (TimeoutError, ValueError) as exc:
        raise PlacesAPIError(f"Could not read the Google Places response: {exc}") from exc

    return data.get("places", [])
