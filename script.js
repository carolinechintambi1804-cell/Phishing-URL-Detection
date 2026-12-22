
const input = document.getElementById("urlInput");
const button = document.getElementById("checkButton");
const result = document.getElementById("result");

const suspiciousWords = [
    "login",
    "verify",
    "update",
    "secure",
    "account",
    "banking",
    "password",
    "signin",
    "wallet",
    "payment"
];

function analyzeURL(rawURL) {

    const url = rawURL.trim();

    if (!url) {
        return {
            error: "Please enter a website URL."
        };
    }

    let parsedURL;

    try {
        const candidate = /^https?:\/\//i.test(url)
            ? url
            : "http://" + url;

        parsedURL = new URL(candidate);

        if (!parsedURL.hostname.includes(".")) {
            throw new Error("Invalid domain");
        }

    } catch {
        return {
            error: "Please enter a valid website URL."
        };
    }

    let score = 0;
    const reasons = [];

    const hostname = parsedURL.hostname;
    const lowerURL = url.toLowerCase();

    if (parsedURL.protocol !== "https:") {
        score++;
        reasons.push("Website does not use HTTPS.");
    }

    if (url.includes("@")) {
        score += 2;
        reasons.push("URL contains an @ symbol.");
    }

    if (/^\d{1,3}(\.\d{1,3}){3}$/.test(hostname)) {
        score += 2;
        reasons.push("Website uses an IP address.");
    }

    if (url.length > 75) {
        score++;
        reasons.push("URL is unusually long.");
    }

    if ((hostname.match(/-/g) || []).length >= 2) {
        score++;
        reasons.push("Domain contains multiple hyphens.");
    }

    const numbers = (hostname.match(/\d/g) || []).length;

    if (numbers >= 4) {
        score++;
        reasons.push("Domain contains many numbers.");
    }

    const foundWords = suspiciousWords.filter(
        word => lowerURL.includes(word)
    );

    if (foundWords.length > 0) {
        score++;
        reasons.push(
            "Suspicious words found: " + foundWords.join(", ")
        );
    }

    let verdict;
    let level;

    if (score >= 3) {
        verdict = "⚠️ Potentially Suspicious URL";
        level = "danger";
    } else if (score >= 1) {
        verdict = "⚡ Use Caution";
        level = "warning";
    } else {
        verdict = "✓ No Obvious Warning Signs";
        level = "safe";
    }

    if (reasons.length === 0) {
        reasons.push(
            "No obvious warning signs were detected."
        );
    }

    return {
        verdict,
        level,
        reasons,
        score
    };
}

function showResult(data) {

    result.className = "result";

    if (data.error) {
        result.classList.add("warning");
        result.textContent = data.error;
        return;
    }

    result.classList.add(data.level);

    const heading = document.createElement("h3");
    heading.textContent = data.verdict;

    const score = document.createElement("p");
    score.textContent = "Risk indicator score: " + data.score;

    const title = document.createElement("p");
    title.textContent = "Analysis details:";

    const list = document.createElement("ul");

    data.reasons.forEach(reason => {
        const item = document.createElement("li");
        item.textContent = reason;
        list.appendChild(item);
    });

    const note = document.createElement("small");
    note.textContent =
        "Note: This is a basic educational URL checker. " +
        "It cannot guarantee that a website is safe or malicious.";

    result.replaceChildren(
        heading,
        score,
        title,
        list,
        note
    );
}

button.addEventListener("click", () => {

    const data = analyzeURL(input.value);

    showResult(data);

});

input.addEventListener("keydown", event => {

    if (event.key === "Enter") {
        button.click();
    }

});
