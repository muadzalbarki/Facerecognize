function capture() {
    const nama = document.getElementById("nama").value;
    fetch("/capture?nama=" + encodeURIComponent(nama))
        .then(res => res.text())
        .then(msg => document.getElementById("status").innerText = msg);
}

function absen() {
    fetch("/absen")
        .then(res => res.text())
        .then(msg => document.getElementById("status").innerText = msg);
}
