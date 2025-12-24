async function loadState() {
    const res = await fetch("/state");
    const data = await res.json();
    document.getElementById("data").innerText =
        JSON.stringify(data, null, 2);
}

setInterval(loadState, 2000);
loadState();