import os
import sys

# === EDITABLE SETTINGS (Tweak anytime without AI tokens) ===
IGNORE_DIRS = {"node_modules", ".git", "dist", "build", "__pycache__", ".next", ".venv"}
ALLOWED_EXTS = {".js", ".jsx", ".ts", ".tsx", ".py", ".html", ".css", ".json", ".sql", ".php"}
OUTPUT_FILE = "project_context.txt"
# ============================================================

def pack_project(root_dir="."):
    packed_files = 0
    try:
        with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
            for dirpath, dirnames, filenames in os.walk(root_dir):
                # Skip ignored folders immediately
                dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
                
                for file in sorted(filenames):
                    ext = os.path.splitext(file)[1].lower()
                    if ext in ALLOWED_EXTS and file != "package-lock.json":
                        full_path = os.path.join(dirpath, file)
                        rel_path = os.path.relpath(full_path, root_dir)
                        try:
                            with open(full_path, "r", encoding="utf-8") as f:
                                content = f.read()
                            out.write(f"\n--- FILE: {rel_path} ---\n{content}\n")
                            packed_files += 1
                        except Exception as file_err:
                            print(f"Skipped {rel_path}: {file_err}")

        print(f"SUCCESS: Packed {packed_files} files into {OUTPUT_FILE}")
    except Exception as e:
        print(f"ERROR: Failed to pack project - {e}")
        sys.exit(1)

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    pack_project(target)
