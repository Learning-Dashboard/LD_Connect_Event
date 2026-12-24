import hmac

LD_API_KEY_HEADER = "X-LD-API-Key"


def verify_api_key(request, api_key):
    """
    Validates the service-to-service API key on the incoming request.

    """
    provided_key = request.headers.get(LD_API_KEY_HEADER, "")

    # Compared as bytes: compare_digest does not accept non-ASCII strings
    return hmac.compare_digest(provided_key.encode("utf-8"), api_key.encode("utf-8"))
