const API = "http://localhost:5000/bookmarks";
async function addBookmark() {
  const title = document.getElementById("title").value;
  const url = document.getElementById("url").value;

  await fetch(API, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, url })
  });

  loadBookmarks();
}

async function loadBookmarks() {
  const res = await fetch(API);
  const data = await res.json();

  const list = document.getElementById("bookmarkList");
  list.innerHTML = "";

  data.forEach(b => {
    const li = document.createElement("li");
    li.innerHTML = `
      <a href="${b.url}" target="_blank">${b.title}</a>
      <button onclick="deleteBookmark('${b._id}')">❌</button>
    `;
    list.appendChild(li);
  });
}

async function deleteBookmark(id) {
  await fetch(API + "/" + id, { method: "DELETE" });
  loadBookmarks();
}

loadBookmarks();