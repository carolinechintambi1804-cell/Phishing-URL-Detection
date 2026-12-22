const input = document.getElementById("urlInput");
const button = document.getElementById("checkButton");
const result = document.getElementById("result");

function showError(message) {
  result.className = "result warning";
  result.textContent = message;
}

async function checkUrl() {
  const url = input.value.trim();
  if (!url) {
    showError("Please enter a website URL first.");
    return;
  }

  button.disabled = true;
  button.textContent = "Checking...";
  result.className = "result hidden";

  try {
    const response = await fetch("/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url })
    });
    const data = await response.json();

    if (data.status !== "success") {
      showError(data.message || "Unable to check this URL.");
      return;
    }

    result.className = `result ${data.level}`;
    const heading = document.createElement("h3");
    heading.textContent = data.verdict;
    const urlLine = document.createElement("p");
    urlLine.textContent = `Checked URL: ${data.url}`;
    const list = document.createElement("ul");

    data.reasons.forEach((reason) => {
      const item = document.createElement("li");
      item.textContent = reason;
      list.appendChild(item);
    });

    const note = document.createElement("small");
    note.textContent = data.note;
    result.replaceChildren(heading, urlLine, list, note);
  } catch (error) {
    showError("Could not connect to the Flask server. Make sure the app is running.");
  } finally {
    button.disabled = false;
    button.textContent = "Check URL";
  }
}

button.addEventListener("click", checkUrl);
input.addEventListener("keydown", (event) => {
  if (event.key === "Enter") checkUrl();
});
