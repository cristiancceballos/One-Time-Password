Install dependencies: 
`pip install -r requirements.txt`

Usage: 
`python main.py --generate-qr`

This will:
  - create and store secret key into secret_file.txt
  - creates a QR code image in QR-code.png

>Open QR-code.png and scan the QR code with Google Authenticator app


`python main.py --get-otp`

This will:
  - retieve secret key from secret_file.txt
  - generates and displays the current TOTP code 

>The code will match the Google Authenticator code. After 30 
seconds, rerun `python main.py --get-otp` to get the latest code

Implementation:
When you run `--generate-qr`, the program creates and stores a 
secret key which is then used in TOTP algorithm using pyotp library. TOTP is then used to set up the URI format for the GA. 
`--get-otp` retrieves the same secret key and generates the code by using the current time. Neither program or GA communicate with eachother, instead they look at the time and get the same answer. 

Files: 
  - README.md
  - main.py
  - requirements.txt
