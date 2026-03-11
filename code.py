import qrcode
import os
import datetime

class QRCodeGenerator:
    @staticmethod
    def __generate_file_name():
        timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
        return f"qr_code_{timestamp}.png"
    
    @staticmethod
    def __generate_qr_code(data, filename):
        # Create a QR code object
        qr = qrcode.QRCode(
            version=1,  # controls the size of the QR code
            error_correction=qrcode.constants.ERROR_CORRECT_L,  # error correction level
            box_size=10,  # size of each box in pixels
            border=4,  # thickness of the border (default is 4)
        )

        # Add data to the QR code
        qr.add_data(data)
        qr.make(fit=True)

        # Create an image from the QR code
        img = qr.make_image(fill_color="black", back_color="white")

        # Save the image to a file
        img.save(filename)

    @staticmethod
    def __isDataInvalid(data):
         return data in {"", None}
        
    
    @staticmethod
    def main():
        data = input("Enter the data for the QR code or url : ").strip()
        if (QRCodeGenerator.__isDataInvalid(data)):
            print("Input cannot be empty")
            return
        filename = QRCodeGenerator.__generate_file_name()
        QRCodeGenerator.__generate_qr_code(data, filename)
        print(f"QR code generated and saved as {os.path.abspath(filename)}")




def main_app():
    while (True):
        QRCodeGenerator.main()
        cont = input("Do you want to generate another QR code? (y/n): ").strip().lower()
        if cont != 'y':
            break


if __name__ == "__main__":
    main_app()
