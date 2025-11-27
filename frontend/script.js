const input = document.getElementById("user-input"); 
const sendBtn = document.getElementById("send-btn");
const clearBtn = document.getElementById("clear-btn");
const chatBox = document.getElementById("chat-box");
const memoryList = document.getElementById("memory-list");

// Append user or AI message immediately
function appendMessage(message, className) {
    const msgDiv = document.createElement("div");
    msgDiv.className = className;
    msgDiv.textContent = message;
    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// AI typing animation
function appendMessageTyping(message, className) {
    const msgDiv = document.createElement("div");
    msgDiv.className = className;
    chatBox.appendChild(msgDiv);

    let index = 0;
    const typingSpeed = 30; // ms per character

    function typeChar() {
        if (index < message.length) {
            msgDiv.textContent += message.charAt(index);
            index++;
            chatBox.scrollTop = chatBox.scrollHeight;
            setTimeout(typeChar, typingSpeed);
        }
    }

    typeChar();
}

// Update memory sidebar (only user queries)
function updateMemory(memory) {
    memoryList.innerHTML = '';
    const userMessages = memory.filter(item => item.role === 'user');

    if (userMessages.length === 0) {
        memoryList.textContent = 'No queries yet.';
        return;
    }

    userMessages.forEach(item => {
        const div = document.createElement("div");
        div.textContent = item.message;
        memoryList.appendChild(div);
    });
}

// Send message to FastAPI
async function sendMessage() {
    const message = input.value.trim();
    if (!message) return;

    appendMessage(message, "user-msg");

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        });

        const data = await response.json();
        appendMessageTyping(data.response, "ai-msg");

        // Update memory sidebar
        updateMemory(data.memory);
    } catch (error) {
        appendMessage("Error: Could not connect to server.", "ai-msg");
    }

    input.value = "";
}

// Clear chat
function clearChat() {
    chatBox.innerHTML = '';
    appendMessage("Chat cleared. Ask me anything!", "ai-msg");
    memoryList.innerHTML = 'No queries yet.';
}

// Event listeners
sendBtn.addEventListener("click", sendMessage);
clearBtn.addEventListener("click", clearChat);
input.addEventListener("keypress", function(e){
    if(e.key === "Enter") sendMessage();
});
