// Tamil speech recognition
const tamilRecognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
tamilRecognition.lang = 'ta-IN';

document.getElementById('voice-btn').onclick = () => {
    tamilRecognition.start();
};

tamilRecognition.onresult = (event) => {
    const tamilText = event.results[0][0].transcript;
    document.getElementById('message-input').value = tamilText;
};
