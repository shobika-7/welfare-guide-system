function updatePriorityInput() {
    const list = document.querySelectorAll("#priority-list .priority-item span");
    const value = Array.from(list).map((el) => el.textContent.trim().toLowerCase()).join(",");
    const input = document.getElementById("priorities-input");
    if (input) input.value = value;
}

function setupPriorityControls() {
    const priorityList = document.getElementById("priority-list");
    if (!priorityList) return;
    priorityList.addEventListener("click", (event) => {
        const target = event.target;
        if (!(target instanceof HTMLElement)) return;
        const item = target.closest(".priority-item");
        if (!item) return;
        if (target.classList.contains("move-up")) {
            const prev = item.previousElementSibling;
            if (prev) { priorityList.insertBefore(item, prev); updatePriorityInput(); }
        }
        if (target.classList.contains("move-down")) {
            const next = item.nextElementSibling;
            if (next) { priorityList.insertBefore(next, item); updatePriorityInput(); }
        }
    });
}

async function sendChatMessage(message) {
    const response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message }),
    });
    return response.json();
}

function setupChatWidget() {
    const openBtn = document.getElementById("chat-open");
    const closeBtn = document.getElementById("chat-close");
    const chatBox = document.getElementById("chat-box");
    const form = document.getElementById("chat-form");
    const input = document.getElementById("chat-input");
    const messages = document.getElementById("chat-messages");
    if (!openBtn || !closeBtn || !chatBox || !form || !input || !messages) return;

    openBtn.addEventListener("click", () => chatBox.classList.remove("hidden"));
    closeBtn.addEventListener("click", () => chatBox.classList.add("hidden"));
    form.addEventListener("submit", async (event) => {
        event.preventDefault();
        const text = input.value.trim();
        if (!text) return;
        const userMessage = document.createElement("div");
        userMessage.className = "user";
        userMessage.textContent = text;
        messages.appendChild(userMessage);
        input.value = "";
        const data = await sendChatMessage(text);
        const botMessage = document.createElement("div");
        botMessage.className = "bot";
        botMessage.textContent = data.reply || "I could not process your request right now.";
        messages.appendChild(botMessage);
        messages.scrollTop = messages.scrollHeight;
    });
}

document.addEventListener("DOMContentLoaded", () => {
    setupPriorityControls();
    setupChatWidget();
    updatePriorityInput();
});
