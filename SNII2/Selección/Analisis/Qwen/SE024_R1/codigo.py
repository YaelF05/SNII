from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

def send_encrypted(secret_key, channel, message):
    '''
    Encrypt the message after creating a cipher,
    and send it over the channel passed as parameter.
    '''
    # Ensure the secret key is 16, 24, or 32 bytes long
    key = secret_key[:32]
    if len(key) < 32:
        key += b'\0' * (32 - len(key))
    elif len(key) > 32:
        key = key[:32]

    # Create a new AES cipher object with the key
    cipher = AES.new(key, AES.MODE_CBC)

    # Pad the message to be a multiple of the block size
    padded_message = pad(message.encode('utf-8'), AES.block_size)

    # Encrypt the message
    encrypted_message = cipher.encrypt(padded_message)

    # Send the encrypted message over the channel
    channel.send(encrypted_message)