"""Sign outbound webhook payloads so customer systems can verify them."""
import hashlib
import hmac
import json


def sign(secret, payload, timestamp):
    body = ("%s." % timestamp) + json.dumps(payload, sort_keys=True)
    return hmac.new(secret.encode(), body.encode(), hashlib.sha256).hexdigest()
