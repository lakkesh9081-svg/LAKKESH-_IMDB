const searchInput = document.getElementById("searchInput");

searchInput.addEventListener("keyup", function () {

    let filter = searchInput.value.toLowerCase();

    let rows = document.querySelectorAll("tbody tr");

    rows.forEach(row => {

        let title = row.querySelector(".movie-title").textContent.toLowerCase();

        if(title.includes(filter)){

            row.style.display = "";
        }

        else{

            row.style.display = "none";
        }

    });

});