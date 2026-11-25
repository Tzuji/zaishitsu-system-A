async function updateStatus() {
  const res = await fetch("/api/status");
  const data = await res.json();
  console.log(data);

  document.getElementById("status").textContent =
    data.state === "present" ? "在室" : "不在";
  document.getElementById("count").textContent = "人数：" + data.count;
  document.getElementById("time").textContent = "更新：" + data.timestamp;
}

updateStatus();
setInterval(updateStatus, 3000);