from Crypto.PublicKey import DSA


def generate_private_key():
    """Generate a DSA private key, export it in OpenSSH format, and return it."""
    key = DSA.generate(2048)
    return key.export_key(format="OpenSSH")