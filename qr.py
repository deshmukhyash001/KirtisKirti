import qrcode

# Website URL
website_url = "https://designeranshuman.my.canva.site/next-level-creative-digital-marketing-solutions"

# Create QR Code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

# Add URL data
qr.add_data(website_url)
qr.make(fit=True)

# Generate QR image
qr_image = qr.make_image(
    fill_color="black",
    back_color="white"
)

# Save image
file_name = "website_qr.png"
qr_image.save(file_name)

print(f"QR Code saved successfully as {file_name}")