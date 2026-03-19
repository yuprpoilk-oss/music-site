from flask import Flask, render_template_string

app = Flask(__name__)

# HTML + CSS + JS كاملين هنا
page = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Music Player Pro</title>

<style>
body {
    margin: 0;
    font-family: Arial;
    background: linear-gradient(135deg, #0f0f1a, #1a1a2e);
    color: white;
    text-align: center;
}

.app {
    padding: 40px;
}

h1 {
    margin-bottom: 20px;
}

.playlist {
    margin: 20px auto;
    width: 300px;
}

.song {
    background: #1f1f2e;
    margin: 10px;
    padding: 12px;
    border-radius: 12px;
    cursor: pointer;
}

.song:hover {
    background: #ff0055;
}

.player {
    margin-top: 30px;
}

audio {
    width: 300px;
}
</style>

</head>
<body>

<div class="app">
    <h1>🎵 Music Player Pro</h1>

    <div class="playlist">
        <div class="song" onclick="playSong('https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3', 'Song 1')">🔥 Song 1</div>
        <div class="song" onclick="playSong('https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3', 'Song 2')">🎧 Song 2</div>
    </div>

    <div class="player">
        <p id="current">Choose a song</p>
        <audio id="audio" controls></audio>
    </div>
</div>

<script>
function playSong(src, title) {
    const audio = document.getElementById("audio");
    const current = document.getElementById("current");

    audio.src = src;
    current.innerText = "Playing: " + title;
    audio.play();
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(page)

if __name__ == "__main__":
    app.run(debug=True)