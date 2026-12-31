"""Small NBT writer. Python values need their NBT type spelled out, except strings, dicts and lists."""
import gzip
import struct


class Tag:
    def __init__(self, kind, value):
        self.kind, self.value = kind, value


def byte(v): return Tag(1, int(v))
def short(v): return Tag(2, int(v))
def integer(v): return Tag(3, int(v))
def long(v): return Tag(4, int(v))
def single(v): return Tag(5, float(v))
def double(v): return Tag(6, float(v))
def ints(v): return Tag(11, list(v))
def longs(v): return Tag(12, list(v))


FORMATS = {1: '>b', 2: '>h', 3: '>i', 4: '>q', 5: '>f', 6: '>d'}


def kind_of(v):
    if isinstance(v, Tag):
        return v.kind
    return {str: 8, list: 9, dict: 10}[type(v)]


def payload(v, out):
    k = kind_of(v)
    if k in FORMATS:
        out.append(struct.pack(FORMATS[k], v.value))
    elif k == 8:
        b = v.encode('utf-8')
        out.append(struct.pack('>H', len(b)) + b)
    elif k == 9:
        kinds = {kind_of(x) for x in v}
        assert len(kinds) <= 1, f'mixed list {kinds}'
        out.append(struct.pack('>bi', kinds.pop() if kinds else 0, len(v)))
        for x in v:
            payload(x, out)
    elif k == 10:
        for name, x in v.items():
            b = name.encode('utf-8')
            out.append(struct.pack('>bH', kind_of(x), len(b)) + b)
            payload(x, out)
        out.append(b'\0')
    elif k == 11:
        out.append(struct.pack('>i%di' % len(v.value), len(v.value), *v.value))
    elif k == 12:
        out.append(struct.pack('>i%dq' % len(v.value), len(v.value), *v.value))


def dump(root):
    out = [struct.pack('>bH', 10, 0)]
    payload(root, out)
    return b''.join(out)


def save(path, root):
    with open(path, 'wb') as f:
        f.write(gzip.compress(dump(root), mtime=0))


# ---------------------------------------------------------------- reading back, for the checks

def load(data):
    """Reads NBT (gzipped or not) into plain Python values."""
    if data[:2] == b'\x1f\x8b':
        data = gzip.decompress(data)
    at = 0

    def take(form):
        nonlocal at
        v = struct.unpack_from(form, data, at)
        at += struct.calcsize(form)
        return v

    def text():
        nonlocal at
        size = take('>H')[0]
        v = data[at:at + size].decode('utf-8', 'replace')
        at += size
        return v

    def value(kind):
        if kind in FORMATS:
            return take(FORMATS[kind])[0]
        if kind == 8:
            return text()
        if kind == 9:
            inner, size = take('>bi')
            return [value(inner) for _ in range(size)]
        if kind == 10:
            out = {}
            while True:
                k = take('>b')[0]
                if not k:
                    return out
                name = text()
                out[name] = value(k)
        size = take('>i')[0]
        return list(take('>%d%s' % (size, {7: 'b', 11: 'i', 12: 'q'}[kind])))

    kind = take('>b')[0]
    text()
    return value(kind)
