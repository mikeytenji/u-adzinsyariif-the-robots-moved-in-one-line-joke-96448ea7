import os

LINE = 'My smart lock changed the door code, texted me a guest pass, and set my curfew to 11 p.m.'


def output_dir():
    raw = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    return os.path.abspath(raw)


def validate(line):
    if not 1 <= len(line) <= 240:
        raise ValueError('entry must be 1 to 240 characters')
    if line.strip() != line or not line.strip():
        raise ValueError('entry must not be blank or padded')
    for char in line:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError('entry must be a single clean line')


def main():
    validate(LINE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, 'entry.txt')
    with open(path, 'w', encoding='utf-8', newline=chr(10)) as handle:
        handle.write(LINE + chr(10))


if __name__ == '__main__':
    main()
