"""Fetch the course videos' captions from YouTube into knowledge/transcripts/.

The transcripts belong to their makers, so this repo holds only our notes and this
script. Needs yt-dlp (https://github.com/yt-dlp/yt-dlp). Run: python3 fetch_transcripts.py
"""
import concurrent.futures as cf, glob, json, os, re, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "knowledge", "transcripts")

def clock(ms):
    s = int(ms // 1000)
    return f"{s//3600}:{s//60%60:02d}:{s%60:02d}" if s >= 3600 else f"{s//60}:{s%60:02d}"

def to_text(path, step=20000):
    """Captions to paragraphs of about 20 seconds, each starting with its time."""
    out, start, words = [], None, []
    for ev in json.load(open(path)).get("events", []):
        text = "".join(s.get("utf8", "") for s in ev.get("segs", [])).replace("\n", " ").strip()
        if not text:
            continue
        if start is None or ev["tStartMs"] - start >= step:
            if words:
                out.append(f"[{clock(start)}] {' '.join(words)}")
            start, words = ev["tStartMs"], []
        words.append(text)
    if words:
        out.append(f"[{clock(start)}] {' '.join(words)}")
    return re.sub(r" +", " ", "\n".join(out))

def fetch(v):
    url = "https://www.youtube.com/watch?v=" + v["video"]
    with tempfile.TemporaryDirectory() as tmp:
        for flag in ("--write-subs", "--write-auto-subs"):      # human captions first
            subprocess.run(["yt-dlp", "--skip-download", "--no-warnings", "-q", flag, "--sub-langs",
                            "en,en-US", "--sub-format", "json3", "-o", tmp + "/v.%(ext)s", url], check=False)
            got = sorted(glob.glob(tmp + "/*.json3"))
            if got:
                text = to_text(got[0])
                head = f"# {v['title']}\nSource: {url}\nCaptions: {'human' if flag == '--write-subs' else 'automatic'}\n\n"
                open(os.path.join(OUT, v["id"] + ".txt"), "w").write(head + text + "\n")
                return v["id"], len(text.split()), flag
    return v["id"], 0, "NONE"

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    videos = json.load(open(os.path.join(HERE, "knowledge", "sources.json")))
    with cf.ThreadPoolExecutor(5) as ex:
        for r in ex.map(fetch, videos):
            print(*r)
