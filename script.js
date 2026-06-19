$(document).ready(function () {

    // Load the main menu when the page opens
    getBotResponse("main");

    // Handle clicks on dynamically created buttons
    $(document).on("click", ".option-btn", function () {

        let choice = $(this).text().trim();

        // Disable previous buttons
        $(this).parent().find("button").prop("disabled", true);

        // Show user's selected option
        addUserMessage(choice);

        // Get bot response
        getBotResponse(choice);

    });

});


/* -------------------------
   Show User Message
-------------------------- */

function addUserMessage(text) {

    let html = `
        <div class="user-message">
            <div class="message">
                <p>${text}</p>
            </div>
        </div>
    `;

    $("#chatBody").append(html);

    scrollBottom();

}


/* -------------------------
   Show Typing Animation
-------------------------- */

function showTyping() {

    let html = `
        <div class="bot-message typing-box">

            <div class="avatar">
                🎓
            </div>

            <div class="message">

                <div class="typing">

                    <span></span>
                    <span></span>
                    <span></span>

                </div>

            </div>

        </div>
    `;

    $("#chatBody").append(html);

    scrollBottom();

}


/* -------------------------
   Remove Typing Animation
-------------------------- */

function removeTyping() {

    $(".typing-box").remove();

}


/* -------------------------
   Get Response From Flask
-------------------------- */

function getBotResponse(choice) {

    showTyping();

    $.ajax({

        url: "/chat",

        type: "POST",

        contentType: "application/json",

        data: JSON.stringify({
            choice: choice
        }),

        success: function (response) {

            setTimeout(function () {

                removeTyping();

                addBotMessage(response.message, response.options);

            }, 800);

        }

    });

}


/* -------------------------
   Show Bot Message
-------------------------- */

function addBotMessage(message, options) {

    let buttons = "";

    options.forEach(function (option) {

        buttons += `
            <button class="option-btn">
                ${option}
            </button>
        `;

    });

    let html = `
        <div class="bot-message">

            <div class="avatar">
                🎓
            </div>

            <div class="message">

                <p>${message}</p>

                <div class="options">

                    ${buttons}

                </div>

            </div>

        </div>
    `;

    $("#chatBody").append(html);

    scrollBottom();

}


/* -------------------------
   Auto Scroll
-------------------------- */

function scrollBottom() {

    let chat = $("#chatBody");

    chat.scrollTop(chat[0].scrollHeight);

}