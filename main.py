import os
import shutil
import sys

def main():
    src_dir = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(src_dir, "picture.png")
    if not os.path.exists(src_path):
        src_path = "picture.png"
    
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst_path = os.path.join(out_dir, "entry.png")
    
    shutil.copyfile(src_path, dst_path)
    
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            shutil.copyfile(src_path, "/output/entry.png")
    except Exception:
        pass
    
    if not os.path.exists(dst_path):
        raise FileNotFoundError(f"Destination not found: {dst_path}")
        
    size = os.path.getsize(dst_path)
    if not (0 < size <= 1048576):
        raise ValueError(f"Invalid file size: {size} bytes")
        
    print(f"Successfully processed {dst_path} with size {size} bytes")

if __name__ == "__main__":
    main()
