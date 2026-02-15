let selectedSymptoms = [];

// SYMPTOM BUTTON TOGGLE
document.querySelectorAll(".symptom-btn").forEach(btn => {
    btn.onclick = () => {
        const symptom = btn.dataset.symptom;

        if (selectedSymptoms.includes(symptom)) {
            selectedSymptoms = selectedSymptoms.filter(s => s !== symptom);
            btn.classList.remove("active");
        } else {
            selectedSymptoms.push(symptom);
            btn.classList.add("active");
        }
    };
});

// DIAGNOSE BUTTON
document.getElementById("diagnoseBtn").onclick = () => {
    const input = document.getElementById("userInput").value.trim();

    if (!input && selectedSymptoms.length === 0) {
        showError("Try: fever cough");
        return;
    }

    fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            message: input,
            symptoms: selectedSymptoms,
            language: "en"
        })
    })
    .then(res => res.json())
    .then(data => {
        console.log("API:", data);

        if (!data.success || !data.predictions || data.predictions.length === 0) {
            showError("No prediction");
            return;
        }

        renderResult(data.predictions[0], data.top_confidence);
    })
    .catch(() => showError("Server error"));
};

// RENDER RESULT
function renderResult(pred, confidence) {
    hideError();
    document.getElementById("resultBox").style.display = "block";

    document.getElementById("diseaseName").innerText = pred.disease;
    document.getElementById("confidence").innerText = confidence.toFixed(1);

    renderList("precautionsList", pred.precautions);
    renderList("remediesList", pred.remedies);
}

function renderList(id, items) {
    const ul = document.getElementById(id);
    ul.innerHTML = "";

    if (!items || items.length === 0) {
        ul.innerHTML = "<li>Consult a doctor</li>";
        return;
    }

    items.forEach(i => {
        const li = document.createElement("li");
        li.innerText = i;
        ul.appendChild(li);
    });
}

// ERROR HANDLING
function showError(msg) {
    const e = document.getElementById("errorBox");
    e.style.display = "block";
    e.innerText = "❌ " + msg;
}

function hideError() {
    document.getElementById("errorBox").style.display = "none";
}
