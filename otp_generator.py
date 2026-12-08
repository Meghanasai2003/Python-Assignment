import secrets
import string

def generate_otp(length=6):
    return ''.join(secrets.choice(string.digits)
                   for _ in range(length))

otp = generate_otp()

print("Secure OTP Generator")
print("--------------------")
print("Generated OTP:", otp)
