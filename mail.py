import zipfile
import pyzipper
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

# Email details
sender_email = "pranalibscproject@gmail.com"
receiver_email = "yashsalvi1999@gmail.com"
password = "wkwfgosewcljcpqh"

# Create a multipart message and set headers
message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = "Password-protected PDF Attachment"

def zip_with_password(input_file, output_zip, password):
    with pyzipper.AESZipFile(output_zip, 'w', compression=zipfile.ZIP_DEFLATED, encryption=pyzipper.WZ_AES) as zf:
        zf.setpassword(password)
        zf.write(input_file)

filename = 'video.zip'
input_video_file = '4.mp4'  # Replace 'video.mp4' with the path to your video file
output_zip_file = 'video.zip'    # Replace 'video.zip' with the desired output ZIP file path
passwordforlock = '123456789123'  # Set your desired password

zip_with_password(input_video_file, output_zip_file, passwordforlock.encode())

attachment_path = output_zip_file
# Create a MIMEBase object
with open(attachment_path, "rb") as attachment:
    part = MIMEBase("application", "octet-stream")
    part.set_payload(attachment.read())

# Encode the attachment
encoders.encode_base64(part)

# Set the filename parameter
part.add_header(
    "Content-Disposition",
    f"attachment; filename= {filename}",
)

# Attach the part to the message
message.attach(part)

# Convert the message to a string
text = message.as_string()

# Create SMTP session for sending the mail
with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login(sender_email, password)
    server.sendmail(sender_email, receiver_email, text)

print("Email sent successfully!")
