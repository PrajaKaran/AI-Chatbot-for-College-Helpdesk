$(document).ready(function() {
    // Auto-scroll to bottom of chat
    function scrollToBottom() {
        var chatBox = document.getElementById("chat-box");
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    $("#chat-form").on("submit", function(event) {
        event.preventDefault();

        // Get user input
        var userText = $("#user-input").val();
        if (userText.trim() === "") return;

        // Display user message
        var userHtml = '<div class="user-message message"><p>' + userText + '</p></div>';
        $("#chat-box").append(userHtml);
        
        // Clear input field
        $("#user-input").val("");
        scrollToBottom();

        // Send AJAX request to Flask backend
        $.ajax({
            data: {
                msg: userText
            },
            type: "POST",
            url: "/get",
        }).done(function(data) {
            // Display bot response
            var botHtml = '<div class="bot-message message"><p>' + data.response + '</p></div>';
            $("#chat-box").append(botHtml);
            scrollToBottom();
        }).fail(function() {
            var errorHtml = '<div class="bot-message message"><p style="color:red;">Error: Could not reach the server.</p></div>';
            $("#chat-box").append(errorHtml);
            scrollToBottom();
        });
    });
});
