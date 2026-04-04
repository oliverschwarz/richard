(function () {
    "use strict";

    var audio = document.getElementById("audio");
    var player = document.getElementById("player");
    var playerPlay = document.getElementById("player-play");
    var playerTitle = document.getElementById("player-title");
    var playerSeek = document.getElementById("player-seek");
    var playerCurrent = document.getElementById("player-current");
    var playerDuration = document.getElementById("player-duration");

    function formatTime(seconds) {
        var total = Math.floor(seconds);
        var min = Math.floor(total / 60);
        var sec = total % 60;
        return min + ":" + (sec < 10 ? "0" : "") + sec;
    }

    function updatePlayButton() {
        playerPlay.textContent = audio.paused ? "\u25B6" : "\u275A\u275A";
        playerPlay.setAttribute("aria-label", audio.paused ? "Play" : "Pause");
    }

    function loadEpisode(src, title) {
        audio.src = src;
        playerTitle.textContent = title;
        player.hidden = false;
        audio.play();
    }

    // Episode click handling via event delegation
    document.addEventListener("click", function (e) {
        var button = e.target.closest(".episode-play");
        if (!button) return;

        var article = button.closest(".episode");
        if (!article) return;

        var src = article.getAttribute("data-src");
        var title = article.querySelector(".episode-title").textContent;
        loadEpisode(src, title);
    });

    // Player play/pause
    playerPlay.addEventListener("click", function () {
        if (audio.paused) {
            audio.play();
        } else {
            audio.pause();
        }
    });

    // Audio events
    audio.addEventListener("play", updatePlayButton);
    audio.addEventListener("pause", updatePlayButton);

    audio.addEventListener("timeupdate", function () {
        playerCurrent.textContent = formatTime(audio.currentTime);
        if (audio.duration) {
            playerSeek.value = (audio.currentTime / audio.duration) * 100;
        }
    });

    audio.addEventListener("loadedmetadata", function () {
        playerDuration.textContent = formatTime(audio.duration);
        playerSeek.value = 0;
    });

    // Seek bar
    playerSeek.addEventListener("input", function () {
        if (audio.duration) {
            audio.currentTime = (playerSeek.value / 100) * audio.duration;
        }
    });
})();
