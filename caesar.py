def caesar_cipher(text, shift, mode):
    """
    Encrypt or decrypt text using the Caesar cipher algorithm.
    
    Args:
        text (str): The text to process
        shift (int): The shift value (0-25 for encryption/decryption)
        mode (str): Either 'encrypt' or 'decrypt'
    
    Returns:
        str: The processed text
        
    Raises:
        ValueError: If mode is not 'encrypt' or 'decrypt'
        TypeError: If text is not a string or shift is not an integer
    """
    # Input validation
    if not isinstance(text, str):
        raise TypeError("Text must be a string")
    
    if not isinstance(shift, int):
        raise TypeError("Shift must be an integer")
    
    if mode not in ['encrypt', 'decrypt']:
        raise ValueError("Mode must be either 'encrypt' or 'decrypt'")
    
    # Normalize shift to 0-25 range
    shift = shift % 26
    
    result = ""
    for char in text:
        if char.isalpha():
            # Determine base ASCII value (A=65 for uppercase, a=97 for lowercase)
            base = ord('A') if char.isupper() else ord('a')
            
            if mode == 'encrypt':
                # Forward shift: (position + shift) % 26
                result += chr((ord(char) - base + shift) % 26 + base)
            else:  # decrypt
                # Backward shift: (position - shift) % 26
                result += chr((ord(char) - base - shift) % 26 + base)
        else:
            # Non-alphabetic characters remain unchanged
            result += char
    
    return result


def validate_input(text, shift, mode):
    """
    Validate input parameters for Caesar cipher.
    
    Args:
        text (str): Text to validate
        shift (int): Shift value to validate
        mode (str): Mode to validate
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not text:
        return False, "Text cannot be empty"
    
    if not isinstance(shift, int) or shift < 0 or shift > 25:
        return False, "Shift must be an integer between 0 and 25"
    
    if mode not in ['encrypt', 'decrypt']:
        return False, "Mode must be either 'encrypt' or 'decrypt'"
    
    return True, None
