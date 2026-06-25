import qrcode
print("======QR CODE GENERATOR======")
data=input("enter text or url :")
img=qrcode.make(data)
file_name=input("enter file name to save (with .png extension): ")
img.save(file_name +".png")
print("qr code generator successfully saved as " + file_name + ".png")
