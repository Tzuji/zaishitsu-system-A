// async＞関数内で非同期処理を行うためのキーワード
async function updateStatus() {
  // python側と通信 api/statusにアクセス
  // レスポンスが返ってきたらresに格納
  const res = await fetch("/api/status");
  // resをJavaScriptで扱えるデータ形式に変換
  const data = await res.json();
  console.log(data);

  // htmlの表示変更
  document.getElementById("count").textContent = "人数：" + data.count;
  document.getElementById("time").textContent = "更新：" + data.timestamp;
}

updateStatus();
setInterval(updateStatus, 3000);