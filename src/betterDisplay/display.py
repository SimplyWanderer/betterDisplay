def d_success(display_text):
    print(f"\033[1;92m[SUCCESS]\033[0m {display_text}")

def d_warning(display_text):
    print(f"\033[1;38;2;255;165;0m[WARNING]\033[0m {display_text}")

def d_error(display_text):
    print(f"\033[1;91m[ERROR]\033[0m {display_text}")

def d_info(display_text):
    print(f"\033[1;38;2;0;85;255m[INFO]\033[0m {display_text}")