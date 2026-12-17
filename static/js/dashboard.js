
document.addEventListener("DOMContentLoaded", function () {

    const progressBar = document.querySelector(".progress-bar");

    if (progressBar) {
        let score = parseFloat(progressBar.dataset.score) || 0;

        score = Math.max(0, Math.min(score, 100));

        progressBar.style.width = score + "%";
    }

});

// Application Analytics Charts
document.addEventListener("DOMContentLoaded", function () {

    const chartItems = document.querySelectorAll(".chart-fill");

    let maxCount = 1;

    chartItems.forEach(function (bar) {
        const count = parseInt(bar.dataset.count) || 0;

        if (count > maxCount) {
            maxCount = count;
        }
    });

    chartItems.forEach(function (bar) {
        const count = parseInt(bar.dataset.count) || 0;
        const percentage = (count / maxCount) * 100;

        bar.style.width = percentage + "%";
    });

    // Career selection progress circle
    const progressCircle = document.querySelector(
        ".career-progress-circle"
    );

    if (progressCircle) {
        const progressText = progressCircle.querySelector("span");
        const score = parseInt(progressText.textContent) || 0;

        progressCircle.style.setProperty(
            "--progress-angle",
            (Math.max(0, Math.min(score, 100)) * 3.6) + "deg"
        );
    }

});
