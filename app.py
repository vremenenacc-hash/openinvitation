from flask import Flask, render_template_string

app = Flask(__name__)

from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Имаш покана! 🎉</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            background-color: #ffe4e1;
            margin: 0;
            overflow: hidden;
        }

        .card {
            background: white;
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.1);
            text-align: center;
            width: 350px;
        }

        h1 {
            color: #273BE2;
            font-size: 24px;
        }

        .box {
            margin-top: 30px;
            position: relative;
            height: 80px;
        }

        button {
            padding: 12px 30px;
            font-size: 18px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-weight: bold;
            position: absolute;
        }

        #yesBtn {
            background-color: #50C878;
            color: white;
            left: 30px;
        }

        #noBtn {
            background-color: #9966CC;
            color: white;
            right: 30px;

            width: 80px;
            height: 45px;
            box-sizing: border-box;

            transition: all 0.1s ease;
        }

        /* Video screen */
        #videoScreen {
            display: none;
            position: fixed;
            inset: 0;
            background: #000;
            justify-content: center;
            align-items: center;
            flex-direction: column;
            z-index: 9999;
        }

        #birthdayVideo {
            width: 90%;
            max-width: 800px;
            max-height: 80vh;
            border-radius: 15px;
        }

        #videoMessage {
            color: white;
            font-size: 24px;
            margin-top: 20px;
            font-family: 'Great Vibes', cursive;
        }
    </style>
</head>

<body>

    <!-- Invitation -->
    <div class="card" id="invitation">
        <h1>Ще дойдеш ли на рождения ми ден? 🥳</h1>

        <div class="box">

            <button
                id="yesBtn"
                onclick="showVideo()">
                ДА
            </button>

            <button
                id="noBtn">
                НЕ
            </button>

        </div>
    </div>


    <!-- Video screen -->
    <div id="videoScreen">

        <video id="birthdayVideo" controls>
            <source src="/birthday.mp4" type="video/mp4">
            Твоят браузър не поддържа видео.
        </video>

        <div id="videoMessage">
            🎉 Знаех си, че ще цъкнеш ДА! 🎉
        </div>

    </div>


    <script>

        const noBtn = document.getElementById('noBtn');

        // Make the NO button run away
        noBtn.addEventListener('mouseover', () => {

            const buttonWidth = noBtn.offsetWidth;
            const buttonHeight = noBtn.offsetHeight;

            const x = Math.random() * (window.innerWidth - buttonWidth);
            const y = Math.random() * (window.innerHeight - buttonHeight);

            noBtn.style.position = 'fixed';
            noBtn.style.left = x + 'px';
            noBtn.style.top = y + 'px';
            noBtn.style.right = 'auto';

        });


        // What happens when YES is clicked
        function showVideo() {

            // Hide invitation
            document.getElementById('invitation').style.display = 'none';

            // Show video screen
            const videoScreen = document.getElementById('videoScreen');
            videoScreen.style.display = 'flex';

            // Play video
            const video = document.getElementById('birthdayVideo');
            video.play();

        }

    </script>

</body>
</html>
"""


@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)


@app.route('/birthday.mp4')
def video():
    from flask import send_from_directory
    return send_from_directory('.', 'birthday.mp4')


if __name__ == '__main__':
    app.run(debug=True)