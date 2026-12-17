"""Desktop downloader for videos you own or have permission to save."""
from pathlib import Path
from queue import Empty, Queue
import re
from threading import Thread
from urllib.parse import parse_qs, urlsplit


def normalize_url(raw):
    url = urlsplit(raw.strip())
    host = url.hostname
    parts = url.path.strip("/").split("/")
    video = ""
    if url.scheme not in {"https", "http"} or url.username is not None:
        raise ValueError("Enter a YouTube video link.")
    if host == "youtu.be" and len(parts) == 1:
        video = parts[0]
    elif host in {"youtube.com", "www.youtube.com", "m.youtube.com"}:
        if url.path == "/watch":
            video = parse_qs(url.query).get("v", [""])[0]
        elif len(parts) == 2 and parts[0] in {"shorts", "live", "embed"}:
            video = parts[1]
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video):
        raise ValueError("Enter a valid watch, Shorts or youtu.be link.")
    return "https://www.youtube.com/watch?v=" + video


def download(url, directory, messages):
    try:
        from pytube import YouTube
        stream = YouTube(url).streams.get_highest_resolution()
        if stream is None:
            raise ValueError("No compatible stream found.")
        saved = stream.download(output_path=directory, timeout=30, skip_existing=True)
        messages.put(("File available", str(Path(saved).resolve())))
    except Exception as error:
        messages.put(("Download failed", str(error)))


def main():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    root = tk.Tk()
    root.title("YouTube Video Downloader")
    messages = Queue()
    panel = ttk.Frame(root, padding=20)
    panel.pack(fill="both", expand=True)
    ttk.Label(panel, text="Video URL").pack(anchor="w")
    entry = ttk.Entry(panel, width=58)
    entry.pack(fill="x", pady=8)
    status = tk.StringVar(value="Save only videos you have permission to download.")

    def poll():
        try:
            title, text = messages.get_nowait()
        except Empty:
            root.after(150, poll)
            return
        button.configure(state="normal")
        status.set(title)
        notify = messagebox.showerror if title == "Download failed" else messagebox.showinfo
        notify(title, text)

    def start():
        try:
            url = normalize_url(entry.get())
        except ValueError as exc:
            messagebox.showerror("Invalid URL", str(exc))
            return
        folder = filedialog.askdirectory(mustexist=True)
        if folder:
            button.configure(state="disabled")
            status.set("Downloading…")
            Thread(target=download, args=(url, folder, messages), daemon=True).start()
            root.after(150, poll)

    button = ttk.Button(panel, text="Download", command=start)
    button.pack(pady=8)
    ttk.Label(panel, textvariable=status).pack()
    entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()
