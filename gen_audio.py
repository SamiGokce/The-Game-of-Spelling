#!/usr/bin/env python3
"""Generate MP3s for every word in the spelling game using Piper TTS."""
import subprocess
import sys
from pathlib import Path

WORDS = {
    "easy": [
        "cat","dog","sun","book","tree","rain","blue","fish","bird","frog",
        "milk","star","moon","ball","cake","pink","farm","lamp","desk","pool",
        "rope","corn","bear","duck","snow","jump","cold","song","fast","road",
    ],
    "medium": [
        "planet","garden","yellow","window","animal","guitar","doctor","flower","bottle","pillow",
        "basket","castle","friend","pencil","silver","jungle","pocket","singer","family","mountain",
        "picture","teacher","morning","brother","chicken","village","perfect","airport","kitchen","evening",
    ],
    "hard": [
        "necessary","receive","separate","believe","occasion","conscience","rhythm","bureaucrat","independent","fluorescent",
        "government","embarrass","millennium","privilege","liaison","cemetery","vacuum","weird","foreign","maintenance",
        "surveillance","acquaintance","questionnaire","occurred","committee","definitely","restaurant","knowledge","mischievous","accommodate",
    ],
    "insurmountable": [
        "floccinaucinihilipilification","antidisestablishmentarianism","pneumonoultramicroscopicsilicovolcanoconiosis","honorificabilitudinitatibus","electroencephalographically",
        "psychoneuroendocrinological","thyroparathyroidectomized","dichlorodifluoromethane","incomprehensibilities","hepaticocholangiocholecystenterostomies",
        "spectrophotofluorometrically","radioimmunoelectrophoresis","psychophysicotherapeutics","otorhinolaryngological","immunoelectrophoretically",
        "counterrevolutionaries","hypercholesterolemia","uncharacteristically","disproportionableness","interdenominationalism",
        "overintellectualization","deinstitutionalization","antiauthoritarianism","subdermatoglyphic","multidimensionality",
        "internationalization","mischaracterization","electrocardiographically","interdisciplinarity","microarchitectures",
    ],
}

AUDIO_DIR = Path("audio")
AUDIO_DIR.mkdir(exist_ok=True)
VOICE = "en_US-lessac-high"

all_words = sorted({w for lst in WORDS.values() for w in lst})
print(f"Generating {len(all_words)} words...")

for i, word in enumerate(all_words, 1):
    wav_path = AUDIO_DIR / f"{word}.wav"
    mp3_path = AUDIO_DIR / f"{word}.mp3"
    if mp3_path.exists():
        print(f"  [{i}/{len(all_words)}] {word}  (skipped, exists)")
        continue

    subprocess.run(
        [".venv/bin/piper", "--model", VOICE, "--output_file", str(wav_path)],
        input=word, text=True, check=True,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(wav_path), "-codec:a", "libmp3lame", "-b:a", "96k", str(mp3_path)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    wav_path.unlink()
    print(f"  [{i}/{len(all_words)}] {word}")

print("Done.")
