#Creating a function that calls out my full name
def my_function(Name):
  print('Full Name:', Name)
  
my_function('Okebunachi Precious Chukwudi')

#Creating another that calls my out first name
def my_function(Fname):
  print('First Name:', Fname)
  
my_function('Precious')

#Calculating lenght of my first name
First_name = 'Precious'
x = (len(First_name))
print ('Length of first name:', x)


#Working on Name encryption, leveraging on string indexing (lenght of Fname = 8)
U = 'ABCDEFGHIGKLMNOPQRSTUVWXYZ '
L = 'abcdefghijklmnopqrstuvwxyz '

#Full name:          O  k  e  b  u  n  a  c  h  i    P  r  e  c  i  o  u  s    C  h  u  k  w  u  d  i
#Name indexing:      14 10 4  1  20 13 0  2  7  8    15 17 4  2  8  14 20 18   2  7  20 10 22 20 3  8
#Encrypted Indexing: 22 18 12 7  2  21 8  10 15 16   23 25 12 10 16 22 2  0    10 15 2  18 4  2  11 16
#Space: Index 26 on both upper and lower case

print('Encrypted Name:'); print(U[22], L[18], L[12], L[7], L[2], L[21], L[8], L[10], L[15], L[16], L[26], U[23], L[25], L[12], L[10], L[16], L[22], L[2], L[0], L[26], U[10], L[15], L[2], L[18], L[4], L[2], L[11], L[16])

#Working on Name decryption, leveraging on string indexing
print('Decrypted Name:'); print(U[14], L[10], L[4], L[1], L[20], L[13], L[0], L[2], L[7], L[8], L[26], U[15], L[17], L[4], L[2], L[8], L[14], L[20], L[18], L[26], U[2], L[7], L[20], L[10], L[22], L[20], L[3], L[8])


#OR (ANOTHER METHOD FOR QUESTION ONE)

def encrypt_name(full_name, key):

    encrypted = ""

    for letter in full_name:

        if letter.isupper():

            position = ord(letter) - ord("A")
            new_position = (position + key) % 26
            encrypted += chr(new_position + ord("A"))

        elif letter.islower():

            position = ord(letter) - ord("a")
            new_position = (position + key) % 26
            encrypted += chr(new_position + ord("a"))

        else:

            # I want to keep spaces and punctuation
            encrypted += letter

    # Reverse the text if the key is even
    if key % 2 == 0:
        encrypted = encrypted[::-1]

    return encrypted


def decrypt_name(encrypted_text, key):

    # If the key is even, reverse first
    if key % 2 == 0:
        encrypted_text = encrypted_text[::-1]

    decrypted = ""

    for letter in encrypted_text:

        if letter.isupper():

            position = ord(letter) - ord("A")
            new_position = (position - key) % 26
            decrypted += chr(new_position + ord("A"))

        elif letter.islower():

            position = ord(letter) - ord("a")
            new_position = (position - key) % 26
            decrypted += chr(new_position + ord("a"))

        else:

            decrypted += letter

    return decrypted


# Main Program

full_name = "Okebunachi Precious Chukwudi"

first_name = "Precious"

key = len(first_name)

encrypted_name = encrypt_name(full_name, key)

decrypted_name = decrypt_name(encrypted_name, key)

print("Original Name:", full_name)
print("Key:", key)
print("Encrypted Name:", encrypted_name)
print("Decrypted Name:", decrypted_name)