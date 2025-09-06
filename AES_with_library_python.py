from Crypto.Cipher import AES

print("Welcome to AES_ECB encryption & decryption!")
keysize = int(input("Enter key size (128/192/256): "))
key = input(f"Enter key, less or equal to {keysize} bits : ").encode()
#lay so byte dung bang keysize
key = key.ljust((int(keysize/8)), b'\0' )

plaintext = input("Enter plaintext, exactly 128 bits: ").encode()

# Mã hoá
cipher = AES.new(key, AES.MODE_ECB)
ciphertext = cipher.encrypt(plaintext)

# Giải mã
decipher = AES.new(key, AES.MODE_ECB)
decrypted = decipher.decrypt(ciphertext)

print("Ciphertext in raw bytes: ", ciphertext)
print("Decrypted:", decrypted)
