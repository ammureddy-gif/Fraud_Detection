document.addEventListener("DOMContentLoaded", () => {

    console.log("Dashboard Loaded");

    const cards = document.querySelectorAll(".card");

    cards.forEach(card => {

        card.addEventListener("mouseenter", () => {

            card.style.transform = "scale(1.05)";
            card.style.transition = "0.3s";

        });

        card.addEventListener("mouseleave", () => {

            card.style.transform = "scale(1)";

        });

    });

});