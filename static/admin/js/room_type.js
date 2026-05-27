// Save Button Alert
document.addEventListener("DOMContentLoaded", function () {

    let saveBtn = document.querySelector(".btn-primary");

    if (saveBtn) {
        saveBtn.addEventListener("click", function (e) {
            e.preventDefault();
            alert("Room Type Saved (Demo)");
        });
    }

});


// Reset Button
document.addEventListener("DOMContentLoaded", function () {

    let resetBtn = document.querySelector(".btn-secondary");

    if (resetBtn) {
        resetBtn.addEventListener("click", function () {
            document.querySelector("form").reset();
        });
    }

});