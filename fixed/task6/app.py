def write_if_safe(path, content):
    with open(path, 'x', encoding='utf-8') as f:
        f.write(content)
