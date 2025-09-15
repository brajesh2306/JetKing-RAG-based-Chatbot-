const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const historyBox = document.getElementById("history");

let chats = JSON.parse(localStorage.getItem("chats")) || [];
let currentChat = null;
let isLoading = false;
let voiceMode = false; // track voice query

// Save chats to localStorage
function saveChats() {
  localStorage.setItem("chats", JSON.stringify(chats));
}

// Render chat history sidebar
function renderHistory() {
  historyBox.innerHTML = "";
  chats.forEach((chat, index) => {
    const item = document.createElement("div");
    item.textContent = chat.title || "New Chat";
    item.onclick = () => loadChat(index);
    historyBox.appendChild(item);
  });
}

// Start new chat
function newChat() {
  currentChat = { title: "New Chat", messages: [] };
  chats.push(currentChat);
  saveChats();
  renderHistory();
  chatBox.innerHTML = "";
}

// Load existing chat
function loadChat(index) {
  currentChat = chats[index];
  chatBox.innerHTML = "";
  currentChat.messages.forEach(m => addMessage(m.text, m.sender, false));
}

// Add message
function addMessage(text, sender, save = true) {
  const msg = document.createElement("div");
  msg.classList.add("message", sender);
  msg.innerText = text;
  chatBox.appendChild(msg);
  chatBox.scrollTop = chatBox.scrollHeight;

  if (save && currentChat) {
    currentChat.messages.push({ text, sender });
    if (currentChat.title === "New Chat" && sender === "user") {
      currentChat.title = text.split(" ").slice(0, 4).join(" ") + "...";
    }
    saveChats();
    renderHistory();
  }
}

// Show typing animation
function showTyping() {
  const typing = document.createElement("div");
  typing.classList.add("message", "bot");
  typing.id = "typing";
  typing.innerHTML = `<div class="typing"><span></span><span></span><span></span></div>`;
  chatBox.appendChild(typing);
  chatBox.scrollTop = chatBox.scrollHeight;
}

function removeTyping() {
  const typing = document.getElementById("typing");
  if (typing) typing.remove();
}

// Send message
async function sendMessage() {
  const query = userInput.value.trim();
  if (!query || isLoading) return;

  if (!currentChat) newChat();

  addMessage(query, "user");
  userInput.value = "";
  isLoading = true;
  sendBtn.disabled = true;
  showTyping();

  try {
    const response = await fetch("http://127.0.0.1:8000/rag_query", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query })
    });

    const data = await response.json();
    removeTyping();
    const botReply = data.answer || "Sorry, I didn’t get that.";
    addMessage(botReply, "bot");

    if (voiceMode) speak(botReply);
    voiceMode = false;

  } catch (err) {
    removeTyping();
    addMessage("⚠️ Error connecting to backend!", "bot");
  } finally {
    isLoading = false;
    sendBtn.disabled = false;
  }
}

// Voice recognition
function startVoice() {
  if (isLoading) return;
  voiceMode = true;
  const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
  recognition.lang = "en-US";
  recognition.start();

  recognition.onresult = (event) => {
    const speechText = event.results[0][0].transcript;
    userInput.value = speechText;
    sendMessage();
  };
}

// TTS
function speak(text) {
  const speech = new SpeechSynthesisUtterance(text);
  speech.lang = "en-US";
  window.speechSynthesis.speak(speech);
}

// Theme toggle
function toggleTheme() {
  document.body.classList.toggle("dark");
  localStorage.setItem("theme", document.body.classList.contains("dark") ? "dark" : "light");
}

// Init
(function init() {
  const savedTheme = localStorage.getItem("theme");
  if (savedTheme === "dark") document.body.classList.add("dark");
  renderHistory();
})();
sendBtn.onclick = sendMessage;
userInput.onkeydown = (e) => { if (e.key === "Enter") sendMessage(); };