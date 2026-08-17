let currentMode = "smart";

const API_URL = "http://127.0.0.1:5000/ask";


// ===============================
// PAGE LOADED
// ===============================

document.addEventListener("DOMContentLoaded", function () {

    console.log("KnowBot AI JavaScript loaded successfully");

    const smartBtn = document.getElementById("smartBtn");
    const irBtn = document.getElementById("irBtn");
    const knowledgeBtn = document.getElementById("knowledgeBtn");

    const sendBtn = document.getElementById("sendBtn");
    const clearBtn = document.querySelector(".clear-btn");

    const input = document.getElementById("questionInput");


    // Smart button
    smartBtn.addEventListener("click", function () {
        selectMode("smart");
    });


    // IR button
    irBtn.addEventListener("click", function () {
        selectMode("ir");
    });


    // Knowledge button
    knowledgeBtn.addEventListener("click", function () {
        selectMode("knowledge");
    });


    // Send button
    sendBtn.addEventListener("click", function () {
        sendQuestion();
    });


    // Enter key
    input.addEventListener("keydown", function (event) {

        if (event.key === "Enter" && !event.shiftKey) {

            event.preventDefault();

            sendQuestion();

        }

    });


    // Clear chat
    if (clearBtn) {

        clearBtn.addEventListener("click", function () {
            clearChat();
        });

    }


    // Example buttons
    document.querySelectorAll(".suggestion-list button").forEach(function (button) {

        button.addEventListener("click", function () {

            input.value = button.textContent.trim();

            input.focus();

        });

    });

});


// ===============================
// SELECT MODE
// ===============================

function selectMode(mode) {

    currentMode = mode;

    const smartBtn = document.getElementById("smartBtn");
    const irBtn = document.getElementById("irBtn");
    const knowledgeBtn = document.getElementById("knowledgeBtn");

    smartBtn.classList.remove("active");
    irBtn.classList.remove("active");
    knowledgeBtn.classList.remove("active");


    if (mode === "smart") {

        smartBtn.classList.add("active");

        document.getElementById("currentMode").textContent = "Smart";

    }


    if (mode === "ir") {

        irBtn.classList.add("active");

        document.getElementById("currentMode").textContent = "IR-Based QA";

    }


    if (mode === "knowledge") {

        knowledgeBtn.classList.add("active");

        document.getElementById("currentMode").textContent = "Knowledge QA";

    }


    console.log("Current mode:", currentMode);

}


// ===============================
// SEND QUESTION
// ===============================

async function sendQuestion() {

    const input = document.getElementById("questionInput");

    const question = input.value.trim();


    if (question === "") {

        alert("Please enter a question.");

        input.focus();

        return;

    }


    addUserMessage(question);


    input.value = "";


    const sendBtn = document.getElementById("sendBtn");

    sendBtn.disabled = true;

    sendBtn.innerHTML = "⏳ Thinking...";


    try {

        console.log("Sending:", question);

        console.log("Mode:", currentMode);


        const response = await fetch(API_URL, {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                question: question,

                mode: currentMode

            })

        });


        console.log("Status:", response.status);


        if (!response.ok) {

            throw new Error(
                "Server returned status " + response.status
            );

        }


        const data = await response.json();


        console.log("Server response:", data);


        addBotMessage(data);

    }


    catch (error) {

        console.error("ERROR:", error);


        addBotMessage({

            answer:
                "Sorry, I could not connect to the Flask server. Please make sure the backend is running.",

            source:
                "Connection Error",

            confidence:
                "0%"

        });

    }


    finally {

        sendBtn.disabled = false;

        sendBtn.innerHTML =
            '<i class="fa-solid fa-paper-plane"></i> Send';

        input.focus();

    }

}


// ===============================
// ADD USER MESSAGE
// ===============================

function addUserMessage(question) {

    const chat =
        document.getElementById("chatMessages");


    const message =
        document.createElement("div");


    message.className =
        "message user-message";


    message.innerHTML = `

        <div class="message-content">

            <div class="message-name">
                You
            </div>

            <div class="message-text">
                ${escapeHTML(question)}
            </div>

            <div class="message-time">
                ${getTime()}
            </div>

        </div>

        <div class="avatar">
            👤
        </div>

    `;


    chat.appendChild(message);


    scrollChat();

}


// ===============================
// ADD BOT MESSAGE
// ===============================

function addBotMessage(data) {

    const chat =
        document.getElementById("chatMessages");


    const message =
        document.createElement("div");


    message.className =
        "message bot-message";


    const answer =
        data.answer || "No answer available.";


    const source =
        data.source || "Unknown";


    const confidence =
        data.confidence || "0%";


    message.innerHTML = `

        <div class="avatar">
            🤖
        </div>

        <div class="message-content">

            <div class="message-name">
                KnowBot AI
            </div>

            <div class="message-text">
                ${escapeHTML(answer)}
            </div>

            <div class="answer-details">

                <span class="source">
                    📚 Source: ${escapeHTML(source)}
                </span>

                <span class="confidence">
                    Confidence: ${escapeHTML(confidence)}
                </span>

            </div>

            <div class="message-time">
                ${getTime()}
            </div>

        </div>

    `;


    chat.appendChild(message);


    scrollChat();

}


// ===============================
// CLEAR CHAT
// ===============================

function clearChat() {

    const chat =
        document.getElementById("chatMessages");


    chat.innerHTML = `

        <div class="message bot-message">

            <div class="avatar">
                🤖
            </div>

            <div class="message-content">

                <div class="message-name">
                    KnowBot AI
                </div>

                <div class="message-text">

                    Hello! I'm KnowBot AI 🤖
                    <br><br>

                    Ask me questions from documents
                    or the healthcare knowledge base.

                </div>

                <div class="message-time">
                    Just now
                </div>

            </div>

        </div>

    `;

}


// ===============================
// SCROLL CHAT
// ===============================

function scrollChat() {

    const chat =
        document.getElementById("chatMessages");


    chat.scrollTop =
        chat.scrollHeight;

}


// ===============================
// TIME
// ===============================

function getTime() {

    return new Date().toLocaleTimeString([], {

        hour: "2-digit",

        minute: "2-digit"

    });

}


// ===============================
// SECURITY
// ===============================

function escapeHTML(text) {

    const div =
        document.createElement("div");


    div.textContent = text;


    return div.innerHTML;

}