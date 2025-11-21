const chatContainer = document.getElementById("chat-container");
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");

function addMessage(text, sender = "user") {
    const row = document.createElement("div");
    row.classList.add("message-row", sender);
    const bubble = document.createElement("div");
    bubble.classList.add("message-bubble");
    bubble.textContent = text;
    row.appendChild(bubble);
    chatContainer.appendChild(row);
    chatContainer.scrollTop = chatContainer.scrollHeight;
}

chatForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const text = userInput.value.trim();
    if (!text) return;

    addMessage(text, "user");
    userInput.value = "";
    userInput.focus();

    const thinkingId = "thinking-" + Date.now();
    const placeholderRow = document.createElement("div");
    placeholderRow.classList.add("message-row", "ai");
    placeholderRow.id = thinkingId;
    const bubble = document.createElement("div");
    bubble.classList.add("message-bubble");
    bubble.textContent = "Thinking...";
    placeholderRow.appendChild(bubble);
    chatContainer.appendChild(placeholderRow);
    chatContainer.scrollTop = chatContainer.scrollHeight;

    try {
        const res = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: text })
        });

        const data = await res.json();

        placeholderRow.remove();
        addMessage(data.reply || "No reply received.", "ai");
    } catch (err) {
        console.error(err);
        placeholderRow.remove();
        addMessage("Error connecting to server.", "ai");
    }
});
