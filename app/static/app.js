const sessionHeaders = { "X-University-Session": "universidad" };

async function api(url, options = {}) {
  const response = await fetch(url, {
    ...options,
    headers: {
      ...sessionHeaders,
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
  });
  const body = await response.json();
  if (!response.ok) {
    throw new Error(body.detail || "No fue posible completar la operación.");
  }
  return body;
}

document.querySelector("#register-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const form = event.currentTarget;
  const data = Object.fromEntries(new FormData(form));
  data.descripcion = data.descripcion || null;
  try {
    await api("/api/objetos", { method: "POST", body: JSON.stringify(data) });
    form.reset();
    await loadObjects();
  } catch (error) {
    alert(error.message);
  }
});

async function loadObjects(keyword = "") {
  const results = document.querySelector("#results");
  try {
    const query = keyword ? `?palabra_clave=${encodeURIComponent(keyword)}` : "";
    const objects = await api(`/api/objetos${query}`);
    results.innerHTML = objects.length
      ? objects.map((item) => `<article class="object-card"><strong>${item.nombre}</strong><br>${item.estado} - ${item.lugar}</article>`).join("")
      : "<p>No se encontraron objetos.</p>";
  } catch (error) {
    results.innerHTML = `<p>${error.message}</p>`;
  }
}

document.querySelector("#search-button").addEventListener("click", () => {
  loadObjects(document.querySelector("#keyword").value);
});

loadObjects();
