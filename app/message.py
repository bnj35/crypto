import math
from typing import List, Tuple, Optional
import re


class RSAMath:
    # Mathematical functions required for RSA cryptography.
    
    @staticmethod
    def gcd(a: int, b: int) -> int:
        
        # Calculate the Greatest Common Divisor using Euclidean algorithm.
        
        # Args:
        #     a (int): First number
        #     b (int): Second number
            
        # Returns:
        #     int: GCD of a and b
        
        while b:
            a, b = b, a % b
        return a
    
    @staticmethod
    def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
        
        # Extended Euclidean Algorithm to find gcd and Bézout coefficients.
        
        # Args:
        #     a (int): First number
        #     b (int): Second number
            
        # Returns:
        #     Tuple[int, int, int]: (gcd, x, y) where ax + by = gcd
        
        if a == 0:
            return b, 0, 1
        
        gcd, x1, y1 = RSAMath.extended_gcd(b % a, a)
        x = y1 - (b // a) * x1
        y = x1
        
        return gcd, x, y
    
    @staticmethod
    def mod_inverse(a: int, m: int) -> Optional[int]:
        
        # Calculate modular multiplicative inverse of a modulo m.
        
        # Args:
        #     a (int): Number to find inverse for
        #     m (int): Modulus
            
        # Returns:
        #     Optional[int]: Modular inverse if it exists, None otherwise
        
        gcd, x, _ = RSAMath.extended_gcd(a, m)
        if gcd != 1:
            return None  # Modular inverse doesn't exist
        return (x % m + m) % m
    
    @staticmethod
    def is_prime(n: int) -> bool:
        
        # Check if a number is prime using trial division.
        
        # Args:
        #     n (int): Number to check
            
        # Returns:
        #     bool: True if prime, False otherwise
        
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        
        for i in range(3, int(math.sqrt(n)) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    @staticmethod
    def factorize(n: int) -> List[int]:
        
        # Simple factorization for small numbers (like RSA keys in puzzles).
        
        # Args:
        #     n (int): Number to factorize
            
        # Returns:
        #     List[int]: List of prime factors
        
        factors = []
        d = 2
        while d * d <= n:
            while n % d == 0:
                factors.append(d)
                n //= d
            d += 1
        if n > 1:
            factors.append(n)
        return factors
    
    @staticmethod
    def pow_mod(base: int, exp: int, mod: int) -> int:
        
        # Efficient modular exponentiation using binary exponentiation.
        
        # Args:
        #     base (int): Base number
        #     exp (int): Exponent
        #     mod (int): Modulus
            
        # Returns:
        #     int: (base^exp) mod mod
        
        result = 1
        base = base % mod
        while exp > 0:
            if exp % 2 == 1:
                result = (result * base) % mod
            exp = exp >> 1
            base = (base * base) % mod
        return result


class RSACipher:
    """Complete RSA encryption/decryption implementation."""
    
    def __init__(self, n: int = None, e: int = None, d: int = None):
        """
        Initialize RSA cipher with public/private key components.
        
        Args:
            n (int): RSA modulus (product of two primes)
            e (int): Public exponent
            d (int): Private exponent (will be calculated if not provided)
        """
        self.n = n
        self.e = e
        self.d = d
        self.p = None
        self.q = None
        self.phi_n = None
        
        if n and e and not d:
            self._calculate_private_key()
    
    def _calculate_private_key(self) -> bool:
        """
        Calculate the private key D from N and E.
        
        Returns:
            bool: True if successful, False if factorization fails
        """
        print(f"\n🔍 CALCULATING PRIVATE KEY")
        print(f"   Given: N = {self.n}, E = {self.e}")
        
        # Step 1: Factorize N to find p and q
        print(f"\n   Step 1: Factorizing N = {self.n}")
        factors = RSAMath.factorize(self.n)
        
        if len(factors) != 2:
            print(f"   ❌ N should be product of exactly 2 primes, found: {factors}")
            return False
        
        self.p, self.q = factors
        print(f"   Found prime factors: p = {self.p}, q = {self.q}")
        print(f"   Verification: {self.p} × {self.q} = {self.p * self.q}")
        
        # Step 2: Calculate φ(n) = (p-1)(q-1)
        self.phi_n = (self.p - 1) * (self.q - 1)
        print(f"\n   Step 2: Calculate φ(n) = (p-1)(q-1)")
        print(f"   φ({self.n}) = ({self.p}-1) × ({self.q}-1) = {self.p-1} × {self.q-1} = {self.phi_n}")
        
        # Step 3: Calculate D = E^(-1) mod φ(n)
        print(f"\n   Step 3: Calculate private key D")
        print(f"   D = E⁻¹ mod φ(n) = {self.e}⁻¹ mod {self.phi_n}")
        
        self.d = RSAMath.mod_inverse(self.e, self.phi_n)
        if self.d is None:
            print(f"   ❌ Cannot find modular inverse of {self.e} mod {self.phi_n}")
            return False
        
        print(f"   Private key D = {self.d}")
        
        # Verification
        verification = (self.e * self.d) % self.phi_n
        print(f"   Verification: E × D mod φ(n) = {self.e} × {self.d} mod {self.phi_n} = {verification}")
        
        return True
    
    def decrypt_number(self, ciphertext: int) -> int:
        # Decrypt a single number using RSA.
        
        # Args:
        #     ciphertext (int): Encrypted number
            
        # Returns:
        #     int: Decrypted number
        if self.d is None or self.n is None:
            raise ValueError("Private key not available for decryption")
        
        return RSAMath.pow_mod(ciphertext, self.d, self.n)
    
    def decrypt_message(self, ciphertext_list: List[int]) -> str:
        # Decrypt a list of encrypted numbers to ASCII text.
        
        # Args:
        #     ciphertext_list (List[int]): List of encrypted numbers
            
        # Returns:
        #     str: Decrypted ASCII text
        print(f"\n🔓 DECRYPTING MESSAGE")
        print(f"   Cipher values: {len(ciphertext_list)} numbers")
        print(f"   Using private key D = {self.d}, modulus N = {self.n}")
        
        decrypted_chars = []
        
        for i, cipher_num in enumerate(ciphertext_list):
            # Decrypt: plaintext = ciphertext^d mod n
            decrypted_num = self.decrypt_number(cipher_num)
            
            # Convert to ASCII character
            try:
                ascii_char = chr(decrypted_num)
                decrypted_chars.append(ascii_char)
                print(f"   {i+1:2d}. {cipher_num:4d} → {decrypted_num:3d} → '{ascii_char}'")
            except ValueError:
                print(f"   {i+1:2d}. {cipher_num:4d} → {decrypted_num:3d} → [Invalid ASCII]")
                decrypted_chars.append(f"[{decrypted_num}]")
        
        message = ''.join(decrypted_chars)
        print(f"\n   ✅ Decrypted message: '{message}'")
        return message
    
    def encrypt_message(self, plaintext: str) -> List[int]:
        """
        Encrypt a text message to list of numbers using RSA.
        
        Args:
            plaintext (str): Text to encrypt
            
        Returns:
            List[int]: List of encrypted numbers
        """
        if self.e is None or self.n is None:
            raise ValueError("Public key not available for encryption")
        
        encrypted_numbers = []
        for char in plaintext:
            ascii_val = ord(char)
            encrypted_num = RSAMath.pow_mod(ascii_val, self.e, self.n)
            encrypted_numbers.append(encrypted_num)
        
        return encrypted_numbers


def solve_alexander_message():
    """Solve Alexander's specific encrypted message."""
    print("\n" + "=" * 80)
    print("🏛️  SOLVING ALEXANDER'S ANCIENT MESSAGE")
    print("=" * 80)
    
    # Alexander's encrypted message
    cipher_values = [2726, 1313, 1992, 884, 2412, 1453, 1230, 2185, 2412, 1992, 
                    1313, 1230, 884, 1992, 281, 1632, 281, 2170, 1453, 1992, 
                    1230, 2185, 2160, 1230, 1992, 745, 1632, 1992, 612, 745, 
                    1632, 1627, 2160, 1313, 1992, 2412, 2185, 2160, 2923, 1313]
    
    # Public key parameters
    N = 3233
    E = 17
    
    print(f"🔑 Public Key: N = {N}, E = {E}")
    
    # Create RSA cipher and calculate private key
    rsa = RSACipher(N, E)
    
    if rsa.d is None:
        print("❌ Failed to calculate private key!")
        return None
    
    # Decrypt the message
    decrypted_message = rsa.decrypt_message(cipher_values)
    
    # Look for coordinates or other patterns
    coordinate_pattern = r'(\d+\.?\d*)[°\s]*(\d+\.?\d*)[\'′\s]*(\d+\.?\d*)[\"″\s]*([NS])\s*(\d+\.?\d*)[°\s]*(\d+\.?\d*)[\'′\s]*(\d+\.?\d*)[\"″\s]*([EW])'
    coord_match = re.search(coordinate_pattern, decrypted_message)
    
    if coord_match:
        print(f"   🗺️  Coordinates detected in message!")
    
    # Check for numbers that might be coordinates
    numbers = re.findall(r'\d+\.?\d*', decrypted_message)
    if numbers:
        print(f"   🔢 Numbers found: {numbers}")
    
    return decrypted_message


def interactive_rsa_decoder():
    """Interactive application for decoding other RSA messages."""
    print("\n" + "=" * 80)
    print("🔧 INTERACTIVE RSA MESSAGE DECODER")
    print("=" * 80)
    print("Use this tool to decrypt other ancient scrolls you may discover!")
    
    while True:
        print("\n📋 Options:")
        print("1. 🔓 Decrypt an RSA message")
        print("2. 🔒 Encrypt a message with RSA")
        print("3. 🚪 Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            try:
                print("\n🔓 RSA DECRYPTION")
                n = int(input("Enter N (modulus): "))
                e = int(input("Enter E (public exponent): "))
                
                print("Enter cipher values (comma-separated):")
                cipher_input = input("Cipher values: ").strip()
                cipher_values = [int(x.strip()) for x in cipher_input.split(',')]
                
                rsa = RSACipher(n, e)
                if rsa.d is not None:
                    message = rsa.decrypt_message(cipher_values)
                    print(f"\n🎉 Decrypted message: '{message}'")
                else:
                    print("❌ Could not calculate private key for these values.")
                    
            except ValueError as e:
                print(f"❌ Invalid input: {e}")
            except Exception as e:
                print(f"❌ Error during decryption: {e}")
        
        elif choice == "2":
            try:
                print("\n🔒 RSA ENCRYPTION")
                n = int(input("Enter N (modulus): "))
                e = int(input("Enter E (public exponent): "))
                message = input("Enter message to encrypt: ")
                
                rsa = RSACipher(n, e)
                encrypted = rsa.encrypt_message(message)
                print(f"\n🔒 Encrypted values: {encrypted}")
                print(f"📋 Copy this for sharing: {', '.join(map(str, encrypted))}")
                
            except ValueError as e:
                print(f"❌ Invalid input: {e}")
            except Exception as e:
                print(f"❌ Error during encryption: {e}")
        
        elif choice == "3":
            print("🏛️ May the ancient wisdom guide your future quests! ⚡")
            break
        
        else:
            print("❌ Invalid choice. Please enter 1-5.")

def main():
    """Main function to run Alexander's message solver."""
    
    # Solve Alexander's specific message
    message = solve_alexander_message()
    
    if message:
        print(f"   Alexander's message has been deciphered: '{message}'")
        
        # Check if the message contains coordinates or treasure location
        if any(keyword in message.lower() for keyword in ['treasure', 'location', 'coordinates', 'latitude', 'longitude']):
            print("🗺️  This message appears to contain location information for the treasure!")
        
        # Uncomment the next line to run the interactive decoder
        #doesn't work in docker for the moment
        # interactive_rsa_decoder()
        
        
    else:
        print("❌ Failed to decrypt Alexander's message. Check the cipher values and keys.")


if __name__ == "__main__":
    main()
