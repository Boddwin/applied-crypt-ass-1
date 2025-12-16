image_file = 'confidential_image.JPG'
file_sent_to_bob = '../bob/encrypted.txt'
alice_signing_key_file = 'alice_signing_key.pem'
bob_public_key_file = 'bob_public_key.crt'

# Open the input file for reading in binary format
f = open(image_file, 'rb')
input_bytes = f.read()
f.close()

# Open the output file for writing in text format
f = open(file_sent_to_bob, 'w+')
# Write the local variable output_text to the file
f.write(output_text)
# Close the file
f.close()
