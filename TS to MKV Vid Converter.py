import subprocess
import os

def clean_path(path: str) -> str:
    # hapus whitespace + newline
    path = path.strip()

    # handle tanda kutip " atau '
    if (path.startswith('"') and path.endswith('"')) or \
       (path.startswith("'") and path.endswith("'")):
        path = path[1:-1]

    return path


def ts_to_mkv():
    input_path = input("Masukkan path file .ts: ")

    # 🔥 bagian penting (sanitize + normalize)
    input_path = os.path.normpath(clean_path(input_path))

    if not os.path.exists(input_path):
        print("❌ File tidak ditemukan!")
        print(f"DEBUG PATH: {input_path}")
        return

    if not input_path.lower().endswith(".ts"):
        print("❌ File harus format .ts")
        return

    # folder script
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # folder output
    output_dir = os.path.join(script_dir, "Output")
    os.makedirs(output_dir, exist_ok=True)

    # nama file output
    filename = os.path.splitext(os.path.basename(input_path))[0]
    output_path = os.path.join(output_dir, filename + ".mkv")

    command = [
        "ffmpeg",
        "-i", input_path,
        "-c", "copy",
        output_path
    ]

    try:
        print("⏳ Converting...")
        subprocess.run(command, check=True)
        print(f"✅ Selesai!\nHasil: {output_path}")
    except subprocess.CalledProcessError:
        print("❌ Gagal convert!")


if __name__ == "__main__":
    ts_to_mkv()