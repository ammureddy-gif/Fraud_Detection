document.addEventListener("DOMContentLoaded", () => {

    const form = document.querySelector("form");

    if(form){

        form.addEventListener("submit", (e) => {

            const amount =
            document.querySelector(
                'input[name="amount"]'
            ).value;

            if(amount <= 0){

                alert(
                    "Transaction amount must be greater than zero"
                );

                e.preventDefault();
                return;
            }

            const button =
            form.querySelector("button");

            button.innerText =
            "Analyzing...";

            button.disabled = true;

        });

    }

});