import os

ENTRY = "I left at 8:30, arrived at 9:47, because I stopped to answer every 'are we there yet?' from my own GPS, all 86 of them."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
