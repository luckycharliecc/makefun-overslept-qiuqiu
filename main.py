import os


def get_line():
    # One legible detail: Qiuqiu, the 3.5 kg Bichon, as the reason.
    parts = [
        "I overslept:",
        "3.5 kg Qiuqiu slept on my chest",
        "like a weighted blanket with a heartbeat,",
        "and moving her felt illegal.",
    ]
    return " ".join(parts)


os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(get_line())
