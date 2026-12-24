# main.py

os = __import__('os')
pathlib = __import__('pathlib')

TEXT = "Canned tuna 1 can, white beans 1/2c, olive oil, lemon juice, chopped parsley, black pepper, 36g protein, flaky bright savory, finish with capers and lemon zest."

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    content = TEXT + '\n'
    
    if not (1 <= len(content) <= 180 and content.strip()):
        raise ValueError("Invalid content")
        
    d = pathlib.Path(out_dir)
    d.mkdir(parents=True, exist_ok=True)
    p = d / 'entry.txt'
    p.write_text(content, encoding='utf-8')
    
    try:
        alt_d = pathlib.Path('/output')
        if alt_d != d:
            alt_d.mkdir(parents=True, exist_ok=True)
            (alt_d / 'entry.txt').write_text(content, encoding='utf-8')
    except Exception:
        pass
        
    print(f"DONE: successfully wrote {len(content)} bytes to {p}")

if __name__ == '__main__':
    main()
