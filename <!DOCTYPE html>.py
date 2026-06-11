<!DOCTYPE html>
<html>
<head>
    <title>Study Timer</title>
</head>
<body>
    <h1>Study Timer</h1>

    <p id="time">0 seconds</p>

    <button onclick="startTimer()">Start</button>
    <button onclick="stopTimer()">Stop</button>

    <script>
        let seconds = 0;
        let timer;

        function startTimer() {
            timer = setInterval(() => {
                seconds++;
                document.getElementById("time").innerText =
                    seconds + " seconds";
            }, 1000);
        }

        function stopTimer() {
            clearInterval(timer);
            alert("You studied for " + seconds + " seconds!");
        }
    </script>
</body>
</html>