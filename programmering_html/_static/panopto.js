function formatDuration(seconds) {
    seconds = Math.ceil(seconds);
    const minutes = Math.floor(seconds / 60);
    const remainingSeconds = seconds % 60;
    return minutes + ":" + String(remainingSeconds).padStart(2, "0");
}

function initPanoptoPlayer(id, sessionId = "61a17ea7-d7d7-4e7a-9350-b4b800ab80db", serverName = "dtu.cloud.panopto.eu") {
    const element = document.getElementById(id);
    const durationElement = element.querySelector(".panopto-duration");
    const player = new EmbedApi(id, {
        serverName: serverName,
        sessionId: sessionId,
        width: "100%",
        height: "100%",
        videoParams: {
            offerviewer: false,
            showtitle: true,
            showbrand: false,
            captions: true,
            interactivity: "none"
        },
        events: {
            onIframeReady: function() {
                durationElement.style.display = "block";
            },
            onStateChange: function(state) {
                if (state === PlayerState.Playing) {
                    console.log("PLAYING!");
                    durationElement.style.display = "none";
                }
            }
        }
    });
    return player;
}