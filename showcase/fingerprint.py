"""One number for everything in a folder: two builds with the same number hold the same world, block for block.

python3 showcase/fingerprint.py <folder>

GitHub prints it for the files it tests, so a build made elsewhere can be compared with the tested one before anyone gets it.
What is packed is unpacked first, because two computers can pack the same thing in different ways.
"""
import gzip
import hashlib
import os
import struct
import sys
import zlib


PLAYED = b'\x04\x00\x0aLastPlayed'


def contents(path):
    data = open(path, 'rb').read()
    if path.endswith('.mca'):
        out = []
        for i in range(1024):
            place = struct.unpack_from('>I', data, i * 4)[0]
            if place:
                at = (place >> 8) * 4096
                size, kind = struct.unpack_from('>IB', data, at)
                body = data[at + 5:at + 4 + size]
                out.append(struct.pack('>I', i) + (zlib.decompress(body) if kind == 2 else gzip.decompress(body) if kind == 1 else body))
        return b''.join(out)
    data = gzip.decompress(data) if data[:2] == b'\x1f\x8b' else data
    at = data.find(PLAYED) + len(PLAYED) if PLAYED in data else 0
    return data[:at] + bytes(8) + data[at + 8:] if at else data          # when it was made is the one thing that always differs


def fingerprint(folder):
    whole, count = hashlib.sha256(), 0
    for root, _, names in sorted(os.walk(folder)):
        for name in sorted(names):
            path = os.path.join(root, name)
            whole.update(os.path.relpath(path, folder).encode() + b'\0' + hashlib.sha256(contents(path)).digest())
            count += 1
    return whole.hexdigest(), count


if __name__ == '__main__':
    number, files = fingerprint(sys.argv[1])
    print(f'fingerprint {number} of {files} files')
