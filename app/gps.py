import re
from typing import Tuple, Optional, List


class CaesarCipher:
    """A class to handle Caesar cipher encryption and decryption."""
    
    def __init__(self):
        self.digits = "0123456789"
    
    def shift_digit(self, digit: str, shift: int) -> str:
        """
        Shift a single digit by the specified amount.
        
        Args:
            digit (str): The digit to shift (0-9)
            shift (int): The number of positions to shift
            
        Returns:
            str: The shifted digit
        """
        if not digit.isdigit():
            return digit
        
        digit_index = self.digits.index(digit)
        shifted_index = (digit_index - shift) % 10
        return self.digits[shifted_index]
    
    def decrypt_numbers(self, encrypted_text: str, shift: int = 4) -> str:
        """
        Decrypt a string of numbers using Caesar cipher.
        
        Args:
            encrypted_text (str): The encrypted text containing numbers
            shift (int): The shift value (default 4 as per the hint)
            
        Returns:
            str: The decrypted text
        """
        decrypted = ""
        for char in encrypted_text:
            decrypted += self.shift_digit(char, shift)
        return decrypted


class CoordinateParser:
    """A class to parse and format geographical coordinates."""
    
    @staticmethod
    def parse_coordinates(decrypted_numbers: str) -> Optional[Tuple[str, str]]:
        """
        Parse decrypted numbers into coordinate format.
        Expected format: XX°XX'XX.X"N X°XX'XX.X"W
        
        Args:
            decrypted_numbers (str): String of decrypted numbers
            
        Returns:
            Tuple[str, str]: Formatted latitude and longitude, or None if parsing fails
        """
        # Remove any non-digit characters
        clean_numbers = re.sub(r'[^0-9]', '', decrypted_numbers)
        
        if len(clean_numbers) < 12:
            return None
        
        # Parse coordinates based on the expected format
        # Assuming format: DDMMSS.D for both lat and lon
        try:
            # For latitude (first 7 digits: DD MM SS.D)
            lat_deg = clean_numbers[0:2]
            lat_min = clean_numbers[2:4]
            lat_sec = clean_numbers[4:6]
            lat_dec = clean_numbers[6:7]
            
            # For longitude (remaining digits: D MM SS.D)
            remaining = clean_numbers[7:]
            if len(remaining) >= 5:
                lon_deg = remaining[0:1]
                lon_min = remaining[1:3]
                lon_sec = remaining[3:5]
                lon_dec = remaining[5:6] if len(remaining) > 5 else "0"
            else:
                return None
            
            latitude = f"{lat_deg}°{lat_min}'{lat_sec}.{lat_dec}\"N"
            longitude = f"{lon_deg}°{lon_min}'{lon_sec}.{lon_dec}\"W"
            
            return latitude, longitude
            
        except (IndexError, ValueError):
            return None

def solve_ancient_puzzle():
    """Solve the main puzzle from the ancient scroll."""
    print("\n" + "=" * 60)
    print("SOLVING THE ANCIENT SCROLL PUZZLE")
    print("=" * 60)
    
    # The encrypted message from the scroll
    encrypted_code = "9153787770964"
    
    print(f"\nEncrypted code: {encrypted_code}")
    print("Hint: 'When the numbers dance and shift four steps'")
    print("This suggests a Caesar cipher with shift = 4")
    
    # Decrypt the message
    cipher = CaesarCipher()
    decrypted = cipher.decrypt_numbers(encrypted_code, 4)
    
    print(f"\nDecrypted numbers: {decrypted}")
    
    # Parse coordinates
    parser = CoordinateParser()
    coordinates = parser.parse_coordinates(decrypted)
    
    if coordinates:
        latitude, longitude = coordinates
        print(f"\n🗺️  COORDINATES REVEALED:")
        print(f"   Latitude:  {latitude}")
        print(f"   Longitude: {longitude}")
        print(f"\n📍 Location: These coordinates point to a specific place!")
        print("   You can enter these coordinates in a mapping service to see the location.")
    else:
        print("\n❌ Could not parse coordinates from decrypted numbers.")
        print(f"   Decrypted string: {decrypted}")
        print("   Please check if the format matches expected coordinate structure.")
    
    return decrypted, coordinates



def main():
    """Main function to run the puzzle solver."""
    solve_ancient_puzzle()
    # Uncomment the line below to enable interactive decoder
    # interactive_decoder()


if __name__ == "__main__":
    main()