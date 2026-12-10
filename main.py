import os
from pathlib import Path
import shutil

def main():
    # Resolve source path and ensure output directory exists
    base_dir = Path(os.environ.get('MAKEFUN_BOT_DIR', '.'))
    src = base_dir / 'entry.txt'
    out_dir = Path('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, out_dir / 'entry.txt')

if __name__ == '__main__':
    main()
