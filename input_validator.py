import re

def validate_input(text, input_type):
    patterns = {
        "email": r'^[\w.-]+@[\w.-]+\.\w{2,}$',
        "phone": r'^\+?[\d\s\-]{7,15}$',
        "password": r'^(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$'
    }
    
    if input_type not in patterns:
        return "Unknown type"
    
    if re.match(patterns[input_type], text):
        return f"✅ Valid {input_type}"
    else:
        return f"❌ Invalid {input_type}"

print("=== Input Validator ===")
while True:
    choice = input("\nValidate (email/phone/password) or 'exit': ").lower()
    if choice == "exit":
        break
    value = input(f"Enter {choice}: ")
    print(validate_input(value, choice))
