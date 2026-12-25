import base64

message = "training-only"
encoded = base64.b64encode(message.encode("utf-8")).decode("ascii")
print(encoded)
