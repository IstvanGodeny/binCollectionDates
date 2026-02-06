import time
import json

from datetime import datetime

from app.core.config import settings
from app.core.security import get_sid, fetch_csrf_and_reference, session

# Fetch the bins data
def fetch_bins_data():
    sid = get_sid()
    csrf_token = fetch_csrf_and_reference(sid)["csrf_token"]
    reference = fetch_csrf_and_reference(sid)["reference"]

    url_for_lookup = f"{settings.BASE}/apibroker/runLookup"
    payload_for_data_request = {
        "stopOnFailure": True,
        "usePHPIntegrations": True,
        "stage_id": "AF-Stage-8bf39bf9-5391-4c24-857f-0dc2025c67f4",
        "stage_name": "Enquiry",
        "formId": "AF-Form-07a98da7-bc6b-4df6-aa46-33a06312acce",
        "formValues": {
            "Section 1": {
                "addressLookup": {
                    "value": {
                        "Section 1": {
                            "postcode_search": {"value": settings.POSTCODE},
                            "YourAddress": {"value": settings.HOUSE_UPRN},
                            "uprnConfirm": {"value": settings.HOUSE_UPRN}
                        }
                    }
                },
                "inputUPRN": {"value": settings.HOUSE_UPRN}
            },
        },
        "tokens": {
            "case_ref": reference,
            "csrf_token": csrf_token,
            "reference": reference,
        }
    }
    params_for_data_request = {
        "id": "5e208cda0d0a0",
        "app_name": "AF-Renderer::Self",
        "sid": sid,
        "_": str(int(time.time() * 1000)),
    }

    response = session.post(url_for_lookup, params=params_for_data_request, json=payload_for_data_request,
                            timeout=30)
    response.raise_for_status()
    data = response.json()

    bins_data = data["integration"]["transformed"]["rows_data"]

    bins_collection = {}
    for values in bins_data.values():
        if values["NextCollectionDate"] != " NaN ":
            bins_collection[values["ServiceItemDescription"]] = values["NextCollectionDate"]
    bins_collection["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


    bins_collection_json = json.dumps(bins_collection, indent=4)

    with open("app/data/bins_collection.json", "w") as file:
        file.write(bins_collection_json)
