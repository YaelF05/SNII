from Crypto.PublicKey import DSA
import base64
import os
import struct


def _ssh_string(value):
    return struct.pack(">I", len(value)) + value


def _ssh_mpint(value):
    if value == 0:
        return b""
    size = (value.bit_length() + 7) // 8
    raw = value.to_bytes(size, "big")
    if raw[0] & 0x80:
        raw = b"\x00" + raw
    return raw


def _export_dsa_openssh(key):
    p = int(key.p)
    q = int(key.q)
    g = int(key.g)
    y = int(key.y)
    x = int(key.x)

    public_blob = (
        _ssh_string(b"ssh-dss")
        + _ssh_string(_ssh_mpint(p))
        + _ssh_string(_ssh_mpint(q))
        + _ssh_string(_ssh_mpint(g))
        + _ssh_string(_ssh_mpint(y))
    )

    check_int = struct.unpack(">I", os.urandom(4))[0]

    private_blob = struct.pack(">II", check_int, check_int)
    private_blob += _ssh_string(b"ssh-dss")
    private_blob += _ssh_string(_ssh_mpint(p))
    private_blob += _ssh_string(_ssh_mpint(q))
    private_blob += _ssh_string(_ssh_mpint(g))
    private_blob += _ssh_string(_ssh_mpint(y))
    private_blob += _ssh_string(_ssh_mpint(x))
    private_blob += _ssh_string(b"")

    pad_len = 8 - (len(private_blob) % 8)
    private_blob += bytes(range(1, pad_len + 1))

    blob = (
        b"openssh-key-v1\x00"
        + _ssh_string(b"none")
        + _ssh_string(b"none")
        + _ssh_string(b"")
        + struct.pack(">I", 1)
        + _ssh_string(public_blob)
        + _ssh_string(private_blob)
    )

    encoded = base64.b64encode(blob).decode("ascii")
    lines = [encoded[i:i + 70] for i in range(0, len(encoded), 70)]
    pem = (
        "-----BEGIN OPENSSH PRIVATE KEY-----\n"
        + "\n".join(lines)
        + "\n-----END OPENSSH PRIVATE KEY-----\n"
    )
    return pem.encode("ascii")


def generate_private_key():
    '''
    Generate a private key using DSA,
    export the key using the OpenSSH format,
    then return it.
    '''
    key = DSA.generate(1024)
    try:
        return key.export_key(format="OpenSSH")
    except (ValueError, TypeError, NotImplementedError):
        return _export_dsa_openssh(key)