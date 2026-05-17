import email
from email.policy import HTTP

# Create a mock multipart body
boundary = b"----WebKitFormBoundary7MA4YWxkTrZu0gW"
body = (
    b"--" + boundary + b"\r\n"
    b"Content-Disposition: form-data; name=\"document\"; filename=\"test.pdf\"\r\n"
    b"Content-Type: application/pdf\r\n\r\n"
    b"%PDF-1.4\r\n\x00\x01\x02\x03\r\n\r\nEND"
    b"\r\n--" + boundary + b"--\r\n"
)

content_type = "multipart/form-data; boundary=----WebKitFormBoundary7MA4YWxkTrZu0gW"
msg_bytes = f"Content-Type: {content_type}\r\n\r\n".encode('utf-8') + body

msg = email.message_from_bytes(msg_bytes, policy=HTTP)

if msg.is_multipart():
    for part in msg.iter_parts():
        print(part.get_content_disposition())
        print(part.get_filename())
        payload = part.get_payload(decode=True)
        print("Payload:", payload)
        if payload == b"%PDF-1.4\r\n\x00\x01\x02\x03\r\n\r\nEND":
            print("SUCCESS! Binary data preserved.")
        else:
            print("FAILED! Binary data mangled.")
