import requests
import time

from app.core.config import settings


session = requests.Session()
session.headers.update(
    {
        "User-Agent": "Mozilla/5.0",
        "Accept": "*/*",
        "Content-Type": "application/json",
        "X-Requested-With": "XMLHttpRequest",
        "Origin": settings.BASE,
        "Referer": f"{settings.BASE}/fillform/?iframe_id=fillform-frame-1&db_id=",
    }
)


# Fetch the session id (sid)
def get_sid():
    url_for_sid = f"{settings.BASE}/authapi/isauthenticated?uri=https%253A%252F%252Fportal.walthamforest.gov.uk%252FAchieveForms%252F%253Fmode%253Dfill%2526consentMessage%253Dyes%2526form_uri%253Dsandbox-publish%253A%252F%252FAF-Process-d62ccdd2-3de9-48eb-a229-8e20cbdd6393%252FAF-Stage-8bf39bf9-5391-4c24-857f-0dc2025c67f4%252Fdefinition.json%2526process%253D1%2526process_uri%253Dsandbox-processes%253A%252F%252FAF-Process-d62ccdd2-3de9-48eb-a229-8e20cbdd6393%2526process_id%253DAF-Process-d62ccdd2-3de9-48eb-a229-8e20cbdd6393&hostname=portal.walthamforest.gov.uk&withCredentials=true"
    response_for_sid = session.get(url_for_sid)
    data_sid = response_for_sid.json()
    sid = data_sid["auth-session"]
    return sid


# Fetch the csrf_token and reference number
def fetch_csrf_and_reference(sid: str):
    url_for_csrf_and_reference = f"{settings.BASE}/api/nextref"
    params_for_csrf_and_ref = {
        "_": str(int(time.time() * 1000)),
        "sid": sid,
    }
    response_for_csrf_and_ref = session.get(url_for_csrf_and_reference, params=params_for_csrf_and_ref,
                                            timeout=30)
    data_token_ref = response_for_csrf_and_ref.json()
    csrf_token = data_token_ref["data"]["csrfToken"]
    reference = data_token_ref["data"]["reference"]
    return {"csrf_token": csrf_token, "reference": reference}
