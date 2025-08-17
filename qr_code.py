import qrcode as qr

img=qr.make("https://www.youtube.com/@kachamsreejareddy3212")
img.save("youtube_qr_code.png")
print("QR code saved  ")
