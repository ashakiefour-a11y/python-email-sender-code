import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Your email credentials
sender_email = "infiniteproducts06@gmail.com"  # Make sure this is typed correctly
sender_password = "leupwaguxzmsmxep"  # App password, no spaces
receiver_email = "hassanahmadahmaf@gmail.com"  # Replace with actual email

# Email content (personalized and professional)
subject = "Your Order with [Store Name] is Successful!"
body = """\
Hi Hassan,

Thank you for your order at [Store Name]! We are happy to inform you that your order has been successfully processed.

You will receive another email once your order ships.

Best regards,
[Your Store Name]
Customer Support Team
"""

# Set up the MIME message
message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = subject
message.attach(MIMEText(body, "plain"))

# Send the email
try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, receiver_email, message.as_string())
    print("Email sent successfully!")
except Exception as e:
    print("Failed to send email:", str(e))
