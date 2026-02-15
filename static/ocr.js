document.getElementById('scan-btn').onclick = () => {
    document.getElementById('image-upload').click();
};

document.getElementById('image-upload').onchange = async (e) => {
    const file = e.target.files[0];
    const formData = new FormData();
    formData.append('image', file);
    
    const response = await fetch('/api/ocr', {
        method: 'POST',
        body: formData
    });
    
    const data = await response.json();
    document.getElementById('scan-result').innerHTML = 
        `<p>Extracted: ${data.text}</p><p>Prediction: ${data.predictions[0]?.disease}</p>`;
};
