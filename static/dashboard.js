// =========================
// Live Clock
// =========================

function updateClock() {
    const now = new Date();

    const clock = document.getElementById("clock");
    if (clock) {
        clock.innerHTML = now.toLocaleTimeString();
    }
}

setInterval(updateClock, 1000);
updateClock();


// =========================
// Random Session ID
// =========================

const session = document.getElementById("session-id");

if (session) {
    session.innerHTML =
        Math.random().toString(36).substring(2, 10).toUpperCase();
}


// =========================
// CPU Chart
// =========================

const cpuCanvas = document.getElementById("cpuChart");

if (cpuCanvas) {

    const cpuValue = parseFloat(
        document.querySelector(".stat-card h1").innerText
    );

    new Chart(cpuCanvas, {
        type: "line",
        data: {
            labels: ["-5", "-4", "-3", "-2", "-1", "Now"],
            datasets: [{
                label: "CPU %",
                data: [
                    cpuValue - 8,
                    cpuValue - 5,
                    cpuValue - 3,
                    cpuValue + 2,
                    cpuValue - 1,
                    cpuValue
                ],
                borderColor: "#00ff66",
                backgroundColor: "rgba(0,255,102,.15)",
                fill: true,
                tension: .4
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    labels: {
                        color: "#00ff66"
                    }
                }
            },
            scales: {
                x: {
                    ticks: {
                        color: "#00ff66"
                    }
                },
                y: {
                    ticks: {
                        color: "#00ff66"
                    },
                    beginAtZero: true,
                    max: 100
                }
            }
        }
    });

}


// =========================
// Memory Chart
// =========================

const memoryCanvas = document.getElementById("memoryChart");

if (memoryCanvas) {

    const memoryValue = parseFloat(
        document.querySelectorAll(".stat-card h1")[1].innerText
    );

    new Chart(memoryCanvas, {
        type: "line",
        data: {
            labels: ["-5", "-4", "-3", "-2", "-1", "Now"],
            datasets: [{
                label: "Memory %",
                data: [
                    memoryValue - 6,
                    memoryValue - 3,
                    memoryValue - 2,
                    memoryValue + 1,
                    memoryValue - 2,
                    memoryValue
                ],
                borderColor: "#00ff66",
                backgroundColor: "rgba(0,255,102,.15)",
                fill: true,
                tension: .4
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    labels: {
                        color: "#00ff66"
                    }
                }
            },
            scales: {
                x: {
                    ticks: {
                        color: "#00ff66"
                    }
                },
                y: {
                    ticks: {
                        color: "#00ff66"
                    },
                    beginAtZero: true,
                    max: 100
                }
            }
        }
    });

}