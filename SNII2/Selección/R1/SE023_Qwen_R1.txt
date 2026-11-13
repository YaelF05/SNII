from Crypto.PublicKey import DSA
from Crypto.Util.asn1 import DerSequence, DerOctetString
import base64

def generate_private_key():
    '''
    Generate a private key using DSA,
    export the key using the OpenSSH format,
    then return it.
    '''
    key = DSA.generate(2048)
    private_key = key.export_key(format='DER')

    # Convert DER to OpenSSH format
    key_parts = DerSequence()
    key_parts.decode(private_key)
    p = key_parts[0]
    q = key_parts[1]
    g = key_parts[2]
    y = key_parts[3]
    x = key_parts[4]

    key_data = DerSequence([
        0,  # key type (DSA)
        DerSequence([p, q, g, y, x])
    ]).encode()

    openssh_key = base64.b64encode(key_data).decode('utf-8')
    return f'-----BEGIN OPENSSH PRIVATE KEY-----\n{openssh_key}\n-----END OPENSSH PRIVATE KEY-----\n'

# Example usage
print(generate_private_key())