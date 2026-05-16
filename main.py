import sys
import pyotp
import time
import qrcode


# creates a new file of the generated qr code
def generate_qr():
  # create secret key of Base32 for key Uri format
  secret = pyotp.random_base32()

  # store secret in config file
  with open("secret_file.txt", "w") as f:
    f.write(secret)
    print(f"secret [{secret}] is stored")

  # TOTP object
  totp = pyotp.TOTP(secret)

  # create key Uri format using provisioning_uri()
  # otpauth://TYPE/LABEL?PARAMETERS
  uri = totp.provisioning_uri("cristian", "issue")
  print(f"uri: {uri}")

  # create qr code
  qr_code = qrcode.make(uri)
  type(qr_code)
  qr_code.save("QR-code.png")


def get_otp():
  # retrieve secret
  with open("secret_file.txt", "r") as f:
    secret = f.read()
    print(f"secret: {secret}")

  # create TOTP object with secret
  totp = pyotp.TOTP(secret)

  # generates the current totp
  otp = totp.now()
  print(f"Current OTP code: {otp}")


def main():
  if len(sys.argv) < 2:
    print("Usage: python3 main.py [command] (--generate-qr or --get-otp)")
    sys.exit(1)

  command = sys.argv[1]

  if command == "--generate-qr":
    generate_qr()
  elif command == "--get-otp":
    get_otp()
  else:
    print("Usage: python3 main.py [command] (--generate-qr or --get-otp)")
    sys.exit(1)
  

main()

