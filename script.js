async function translateText() {
    const text = document.getElementById("inputText").value;
    const target = document.getElementById("targetLang").value;

    if (!text) {
        alert("Please enter text!");
        return;
    }

    const response = await fetch("/translate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text, target })
    });

    const data = await response.json();

    document.getElementById("outputText").value = data.translatedText;
}

function copyText() {
    const output = document.getElementById("outputText");
    output.select();
    document.execCommand("copy");
    alert("Copied to clipboard!");
}