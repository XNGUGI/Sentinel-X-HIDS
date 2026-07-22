function refreshDashboard() {

    fetch("/dashboard")
    .then(response => response.text())
    .then(html => {

        let parser = new DOMParser();
        let doc = parser.parseFromString(html, "text/html");

        // Update cards
        document.querySelector(".cards").innerHTML =
            doc.querySelector(".cards").innerHTML;

        // Update alerts table
        document.querySelector("#alerts-table").innerHTML =
            doc.querySelector("#alerts-table").innerHTML;

    });

}

// Refresh every 5 seconds
setInterval(refreshDashboard, 5000);