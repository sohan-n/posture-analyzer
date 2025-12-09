const axios = require("axios");

let ws = null;

function connectWS() {
  ws = new WebSocket("ws://localhost:8000/ws");

  ws.onopen = () => {
    console.log("WebSocket connected");
  };

  ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    const labelEl = document.getElementById("posture-label");
    const label = data.label ? data.label.toUpperCase() : "UNKNOWN";
    labelEl.textContent = label;
    labelEl.className = "status " + (data.label || "");

    document.getElementById("metrics").textContent = JSON.stringify(
      data.metrics || {},
      null,
      2
    );

    if (data.frame) {
      document.getElementById("video-feed").src =
        "data:image/jpeg;base64," + data.frame;
    }

    // simple counts for potential trend chart later
    window.totalCount = (window.totalCount || 0) + 1;
    if (data.label === "bad") {
      window.badCount = (window.badCount || 0) + 1;
      new Notification("Posture Alert", {
        body: "Your posture needs correction!",
      });
    }
  };

  ws.onclose = () => {
    console.log("WebSocket disconnected, retrying...");
    setTimeout(connectWS, 2000);
  };
}

connectWS();

document.getElementById("start-btn").onclick = () => {
  axios.post("http://localhost:8000/start");
};

document.getElementById("stop-btn").onclick = () => {
  axios.post("http://localhost:8000/stop");
};

document.getElementById("calib-add").onclick = () => {
  axios.post("http://localhost:8000/calibrate/add", {});
};

document.getElementById("calib-finalize").onclick = () => {
  axios.post("http://localhost:8000/calibrate/finalize");
};

document.getElementById("save-settings").onclick = () => {
  axios.post("http://localhost:8000/settings", {
    sensitivity: document.getElementById("sensitivity-slider").value,
    cooldown: document.getElementById("cooldown-input").value,
  });
};

