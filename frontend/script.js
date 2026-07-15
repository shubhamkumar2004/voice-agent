const button = document.getElementById("recordButton");

const transcriptElement = document.getElementById("transcript");
const replyElement = document.getElementById("reply");

let mediaRecorder;
let audioChunks = [];

let isRecording = false;

button.addEventListener("click", async () => {

    if (!isRecording) {

        const stream = await navigator.mediaDevices.getUserMedia({
            audio: true
        });

        mediaRecorder = new MediaRecorder(stream);

        audioChunks = [];

        mediaRecorder.ondataavailable = (event) => {
            audioChunks.push(event.data);
        };

        mediaRecorder.onstop = async () => {

            try {

                button.innerText = "🤔 Thinking...";

                const audioBlob = new Blob(audioChunks, {
                    type: "audio/webm"
                });

                const formData = new FormData();

                formData.append(
                    "file",
                    audioBlob,
                    "speech.webm"
                );

                const response = await fetch(
                    "http://127.0.0.1:8000/voice-chat",
                    {
                        method: "POST",
                        body: formData
                    }
                );

                const result = await response.json();

                transcriptElement.innerText = result.transcript;
                replyElement.innerText = result.reply;

                const audioUrl =
                    "http://127.0.0.1:8000/outputs/" +
                    result.audio_file +
                    "?t=" +
                    Date.now();

                const audio = new Audio(audioUrl);

                button.innerText = "🔊 Speaking...";

                // Force browser to fetch the latest file
                audio.load();

                await audio.play();

                audio.onended = () => {
                    button.innerText = "🎤 Start Recording";
                };

            } catch (error) {

                console.error(error);

                button.innerText = "❌ Error";

            }

        };

        mediaRecorder.start();

        isRecording = true;

        button.innerText = "⏹ Stop Recording";

    } else {

        mediaRecorder.stop();

        isRecording = false;

    }

});