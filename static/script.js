// ---------------------------
// 🌙 Dark Mode
// ---------------------------

function toggleDarkMode() {

    document.body.classList.toggle("dark");

}


// ---------------------------
// ⏱ Timer
// ---------------------------

let seconds = 0;

let minutes = 0;

const timer = document.getElementById("timer");

setInterval(function () {

    seconds++;

    if (seconds == 60) {

        minutes++;

        seconds = 0;

    }

    let min =
        minutes < 10 ? "0" + minutes : minutes;

    let sec =
        seconds < 10 ? "0" + seconds : seconds;

    if (timer) {

        timer.innerHTML = min + " : " + sec;

    }

}, 1000);


// ---------------------------
// 🎉 Confetti Animation
// ---------------------------

function launchConfetti() {

    for (let i = 0; i < 80; i++) {

        let confetti = document.createElement("div");

        confetti.innerHTML = "🎉";

        confetti.style.position = "fixed";

        confetti.style.left = Math.random() * 100 + "vw";

        confetti.style.top = "-20px";

        confetti.style.fontSize = (15 + Math.random() * 20) + "px";

        confetti.style.transition = "top 3s linear";

        document.body.appendChild(confetti);

        setTimeout(() => {

            confetti.style.top = "100vh";

        }, 100);

        setTimeout(() => {

            confetti.remove();

        }, 3500);

    }

}


// ---------------------------
// 🚀 Auto Confetti
// Runs only on Winner Page
// ---------------------------

window.onload = function () {

    let title = document.querySelector("h1");

    if (title && title.innerText.includes("Congratulations")) {

        launchConfetti();

    }

};