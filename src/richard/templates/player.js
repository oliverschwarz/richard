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
        var hrs = Math.floor(total / 3600);
        var min = Math.floor((total % 3600) / 60);
        var sec = total % 60;
        var pad = sec < 10 ? "0" : "";
        if (hrs > 0) {
            var padMin = min < 10 ? "0" : "";
            return hrs + ":" + padMin + min + ":" + pad + sec;
        }
        return min + ":" + pad + sec;
    }

    function updatePlayButton() {
        playerPlay.textContent = audio.paused ? "\u25B6" : "\u275A\u275A";
        playerPlay.setAttribute("aria-label", audio.paused ? "Play" : "Pause");
    }

    function setActiveEpisode(article) {
        var prev = document.querySelector(".episode.is-playing");
        if (prev) {
            prev.classList.remove("is-playing");
            prev.querySelector(".episode-play").textContent = "\u25B6";
        }
        if (article) {
            article.classList.add("is-playing");
            article.querySelector(".episode-play").textContent = "\u275A\u275A";
        }
    }

    function loadEpisode(article) {
        var src = article.getAttribute("data-src");
        var title = article.querySelector(".episode-title").textContent;
        audio.src = src;
        playerTitle.textContent = title;
        player.hidden = false;
        document.body.classList.add("player-visible");
        setActiveEpisode(article);
        audio.play().catch(function () {});
    }

    // Episode click handling — whole card is clickable
    document.addEventListener("click", function (e) {
        var article = e.target.closest(".episode");
        if (!article) return;

        // If clicking the currently playing episode, toggle play/pause
        if (article.classList.contains("is-playing")) {
            if (audio.paused) {
                audio.play().catch(function () {});
            } else {
                audio.pause();
            }
            return;
        }

        loadEpisode(article);
    });

    // Player play/pause
    playerPlay.addEventListener("click", function () {
        if (audio.paused) {
            audio.play().catch(function () {});
        } else {
            audio.pause();
        }
    });

    // Audio events
    audio.addEventListener("play", function () {
        updatePlayButton();
        var active = document.querySelector(".episode.is-playing");
        if (active) {
            active.querySelector(".episode-play").textContent = "\u275A\u275A";
        }
    });

    audio.addEventListener("pause", function () {
        updatePlayButton();
        var active = document.querySelector(".episode.is-playing");
        if (active) {
            active.querySelector(".episode-play").textContent = "\u25B6";
        }
    });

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
