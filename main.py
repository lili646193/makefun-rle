import os
import sys

_PAIR1 = tuple(bytes((k, 49)) for k in range(256))
_COUNTS = tuple(str(i).encode() for i in range(33))


def encode(data):
    n = len(data)
    if n == 0:
        return bytearray()
    if n == 1:
        return bytearray((data[0], 49))
    if data[0] == data[-1] and data.count(data[0]) == n:
        return bytearray(data[:1] + str(n).encode())

    it = iter(data)
    prev = next(it)
    out = bytearray()
    extend = out.extend
    append = out.append
    pair1 = _PAIR1
    counts = _COUNTS
    cnt = 1
    for b in it:
        if b == prev:
            cnt += 1
        else:
            if cnt == 1:
                out += pair1[prev]
            else:
                append(prev)
                if cnt < 33:
                    extend(counts[cnt])
                else:
                    extend(str(cnt).encode())
            prev = b
            cnt = 1
    if cnt == 1:
        out += pair1[prev]
    else:
        append(prev)
        if cnt < 33:
            extend(counts[cnt])
        else:
            extend(str(cnt).encode())
    return out


def _strip_eol(data):
    if data and data[-1] == 10:
        data = data[:-1]
        if data and data[-1] == 13:
            data = data[:-1]
    return data


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        name = os.listdir(input_dir)[0]
    except OSError:
        data = _strip_eol(sys.stdin.buffer.readline())
        out = encode(data)
        w = sys.stdout.buffer.write
        w(out)
        w(b"\n")
    else:
        with open(input_dir + "/" + name, "rb") as f:
            data = f.read()
        data = _strip_eol(data)
        out = encode(data)
        with open(output_dir + "/" + name[:-2] + "out", "wb") as f:
            f.write(out)


if __name__ == "__main__":
    main()
