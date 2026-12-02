async function updateHistory() {
    const res = await fetch("/api/history");
    const data = await res.json();

    console.log(data);

    const historyBody = document.getElementById("history-body");
    console.log("history-body:", historyBody);
    // 表示をリセット
    historyBody.replaceChildren();

    // 履歴を1件ずつ表示
    data.forEach(item => {
        const row = document.createElement("tr");
        // 日時
        const timeCell = document.createElement("td");
        timeCell.textContent = item.timestamp;
        // 人数
        const countCell = document.createElement("td");
        countCell.textContent = item.count + "人";


        row.appendChild(timeCell);
        row.appendChild(countCell);

        historyBody.appendChild(row);
    });
}

updateHistory();
setInterval(updateHistory, 3000);
