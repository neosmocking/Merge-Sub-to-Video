import subprocess
from pathlib import Path
import tkinter as tk
from tkinter import filedialog


# ============================================================
# LANGUAGE MAP
# ============================================================
# Dictionary ini menerjemahkan kode bahasa dari nama file subtitle
# menjadi:
#   (kode ISO untuk container MKV, nama bahasa yang tampil di player)
#
# Contoh:
# Movie.eng.srt -> ("eng", "English")
#
LANG_MAP = {

    # English
    "eng": ("eng", "English"),
    "en": ("eng", "English"),

    # Indonesian
    "ind": ("ind", "Indonesian"),
    "id": ("ind", "Indonesian"),

    # Japanese
    "jpn": ("jpn", "Japanese"),
    "jp": ("jpn", "Japanese"),

    # Korean
    "kor": ("kor", "Korean"),
    "kr": ("kor", "Korean"),

    # Chinese
    "chi": ("chi", "Chinese"),
    "zho": ("chi", "Chinese"),
    "cn": ("chi", "Chinese"),

    # Russian
    "rus": ("rus", "Russian"),
    "ru": ("rus", "Russian"),

    # Spanish
    "spa": ("spa", "Spanish"),
    "es": ("spa", "Spanish"),

    # French
    "fre": ("fre", "French"),
    "fr": ("fre", "French"),

    # German
    "ger": ("ger", "German"),
    "de": ("ger", "German"),

    # Italian
    "ita": ("ita", "Italian"),
    "it": ("ita", "Italian"),

    # Portuguese
    "por": ("por", "Portuguese"),
    "pt": ("por", "Portuguese"),

    # Arabic
    "ara": ("ara", "Arabic"),
    "ar": ("ara", "Arabic"),

    # Thai
    "tha": ("tha", "Thai"),
    "th": ("tha", "Thai"),

    # Vietnamese
    "vie": ("vie", "Vietnamese"),
    "vi": ("vie", "Vietnamese"),
}


# ============================================================
# PILIH VIDEO
# ============================================================
# Membuka file dialog untuk memilih video
#
def pilih_video():

    root = tk.Tk()
    root.withdraw()

    file = filedialog.askopenfilename(
        title="Pilih Video",
        filetypes=[("Video Files", "*.mp4 *.mkv *.mov *.avi")]
    )

    return Path(file)


# ============================================================
# CARI SUBTITLE DI FOLDER YANG SAMA
# ============================================================
# Script akan mencari subtitle dengan pola seperti:
#
# Movie.eng.srt
# Movie.ind.srt
# Movie.jpn.srt
#
# Jadi yang dicari adalah:
#   nama_video + "." + kode_bahasa + ".srt"
#
def cari_subtitle(video):

    folder = video.parent
    base = video.stem

    subs = []

    for f in folder.glob(f"{base}.*"):

        # hanya menerima format subtitle umum
        if f.suffix.lower() in [".srt", ".ass", ".ssa", ".vtt"]:

            parts = f.name.split(".")

            # memastikan ada kode bahasa
            if len(parts) >= 3:

                code = parts[-2].lower()

                if code in LANG_MAP:

                    subs.append((f, LANG_MAP[code]))

    return subs


# ============================================================
# MERGE VIDEO + MULTIPLE SUBTITLE
# ============================================================
# Fungsi ini membuat command FFmpeg yang kira-kira seperti:
#
# ffmpeg -i video.mkv -i sub1.srt -i sub2.srt ...
#
def merge(video, subs):

    output = video.with_name(video.stem + "_multi_sub.mkv")

    cmd = ["ffmpeg", "-i", str(video)]

    # menambahkan semua subtitle sebagai input
    for sub, _ in subs:
        cmd += ["-i", str(sub)]

    # map semua stream video/audio dari file utama
    cmd += ["-map", "0"]

    # map semua subtitle
    for i in range(len(subs)):
        cmd += ["-map", str(i+1)]

    # copy stream tanpa re-encode
    cmd += ["-c", "copy"]

    default_index = None

    # menulis metadata bahasa dan title
    for i, (_, (lang_code, lang_name)) in enumerate(subs):

        cmd += [f"-metadata:s:s:{i}", f"language={lang_code}"]
        cmd += [f"-metadata:s:s:{i}", f"title={lang_name}"]

        # jika bahasa Indonesian ditemukan
        # jadikan default subtitle
        if lang_code == "ind":
            default_index = i

    # set subtitle default
    if default_index is not None:
        cmd += [f"-disposition:s:{default_index}", "default"]

    cmd.append(str(output))

    subprocess.run(cmd)


# ============================================================
# PROGRAM UTAMA
# ============================================================

video = pilih_video()

subs = cari_subtitle(video)

print("Subtitle ditemukan:")
for s in subs:
    print(s)

merge(video, subs)