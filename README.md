📱 Python QR Code Generator

A lightweight and user-friendly Python CLI tool for generating QR codes from URLs or text input.
This project automatically creates timestamped QR code images and saves them locally, making it convenient for developers, marketers, and anyone who needs quick QR code generation.

Designed with clean architecture, modular code structure, and simplicity in mind, this tool demonstrates practical usage of Python libraries, file handling, and class-based design.

🚀 Features

✔ Generate QR codes instantly from any URL or text
✔ Automatic timestamp-based file naming to prevent overwriting
✔ Simple command-line interface
✔ Clean object-oriented Python design
✔ Lightweight dependency footprint
✔ Cross-platform support (Windows / Linux / macOS)

🛠️ Tech Stack

Python 3

qrcode (Python Library)

Pillow (Image Processing Dependency)

Standard Python modules:

os

datetime

📦 Installation
1️⃣ Clone the Repository
git clone https://github.com/MuhammadMuneebMubashar/qr-code-generator.git
2️⃣ Navigate into the Project Directory
cd qr-code-generator
3️⃣ Install Dependencies
pip install qrcode[pil]
▶️ How to Run the Program

Run the script using Python:

python main.py

You will see a prompt:

Enter the url:

Example input:

https://github.com

The program will generate a QR code and save it automatically.

Example output:

QR code generated and saved as /your/path/qr_code_20260311123045.png
📂 Output

Generated QR codes are saved in the project directory with a timestamped filename:

qr_code_YYYYMMDDHHMMSS.png

Example:

qr_code_20260311124510.png

This ensures that each generated QR code is unique and does not overwrite previous files.

🔁 Generate Multiple QR Codes

After generating a QR code, the program asks:

Do you want to generate another QR code? (y/n)

y → generate another QR code

n → exit the program

📁 Project Structure
qr-code-generator
│
├── code.py
├── README.md
└── .gitignore
🧠 How It Works

The program uses a class-based architecture:

QRCodeGenerator

Responsible for:

Generating timestamp-based filenames

Creating QR codes

Saving images to disk

Key methods:

__generate_file_name()
__generate_qr_code()
main()

The application loop is managed by:

main_app()

which allows users to generate multiple QR codes in one session.

💡 Example Use Cases

Sharing website links

Event registration links

Product QR codes

Contact information

Educational demonstrations

Developer tooling

📈 Future Improvements

Potential enhancements include:

Custom QR colors

Logo embedding

Batch QR code generation

GUI interface

API support

Export formats (SVG / PDF)

🤝 Contributing

Contributions are welcome! If you would like to improve this project:

Fork the repository

Create a new feature branch

Submit a pull request

⭐ Support

If you found this project useful:

⭐ Star the repository
🐛 Report issues
💡 Suggest new features

📜 License

This project is open-source and available under the MIT License.

👨‍💻 Author

Developed with ❤️ using Python.