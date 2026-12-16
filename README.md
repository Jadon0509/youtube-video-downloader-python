# 📺 YouTube Video Downloader

A simple desktop GUI application built with **Python (Tkinter)** that lets you download YouTube videos by just pasting the video URL.

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- 🎯 Simple and clean GUI interface
- 🔗 Paste any YouTube video URL and download instantly
- 📥 Automatically downloads the highest resolution available
- ⚠️ Error handling with popup alerts
- ✅ Success/failure notifications

## 🖼️ Screenshot

![Desktop application preview](Screenshot%20%28377%29.png)

[View the second screenshot](Screenshot%20%28378%29.png)

```
Enter YouTube Video URL: [___________________]
              [ Download ]
```

## 🛠️ Tech Stack

- **Python 3**
- **Tkinter** – for GUI
- **pytube** – for downloading YouTube videos

## 📦 Installation

1. Clone the repository
   ```bash
   git clone https://github.com/Jadon0509/youtube-video-downloader-python.git
   cd youtube-video-downloader-python
   ```

2. Create a virtual environment (optional but recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. Install the dependencies
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Usage

Run the application:
```bash
python main.py
```

1. Paste the YouTube video URL in the input box.
2. Click the **Download** button.
3. Wait for the success message — your video will be saved in the project folder.

## ⚠️ Known Issue

`pytube` frequently breaks whenever YouTube updates its internal API (you may see errors like `HTTP Error 400` or `regex pattern` errors). If downloads fail:

- Make sure you have the **latest version** of pytube:
  ```bash
  pip install --upgrade pytube
  ```
- If the issue persists, consider switching to the actively maintained fork **[pytubefix](https://pypi.org/project/pytubefix/)**, which is more reliable for current YouTube changes.

## 📁 Project Structure

```
youtube-video-downloader-python/
├── main.py           # Main application file
├── requirements.txt  # Python dependencies
├── README.md         # Project documentation
└── gitignore          # Ignore patterns
```

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/Jadon0509/youtube-video-downloader-python/issues).

## 📄 License

This project is licensed under the MIT License.

## ⚖️ Disclaimer

This tool is for **educational purposes only**. Downloading copyrighted content without permission may violate YouTube's Terms of Service. Use responsibly.
