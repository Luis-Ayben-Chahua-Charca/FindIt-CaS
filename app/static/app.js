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

function el(tag, text, className) {
  const element = document.createElement(tag);
  if (text !== undefined && text !== null) {
    element.textContent = String(text);
  }
  if (className) {
    element.className = className;
  }
  return element;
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

async function loadObjects() {
  const results = document.querySelector("#results");
  results.replaceChildren(el("p", "Cargando objetos..."));

  const form = document.querySelector("#search-form");
  const values = new FormData(form);
  const params = new URLSearchParams();
  for (const [key, value] of values.entries()) {
    if (value) {
      params.set(key, value);
    }
  }

  try {
    const query = params.toString();
    const objects = await api(`/api/objetos${query ? `?${query}` : ""}`);
    results.replaceChildren();

    if (!objects.length) {
      results.append(el("p", "No se encontraron objetos."));
      return;
    }

    for (const item of objects) {
      const card = el("article", undefined, "object-card");
      card.append(el("strong", item.nombre));
      card.append(el("br"));
      card.append(document.createTextNode(`${item.estado} - ${item.lugar}`));
      const detailButton = el("button", "Ver detalle");
      detailButton.type = "button";
      detailButton.addEventListener("click", () => showDetail(item.id));
      card.append(el("br"));
      card.append(detailButton);
      results.append(card);
    }
  } catch (error) {
    results.replaceChildren(el("p", error.message));
  }
}

async function showDetail(objectId) {
  const detail = document.querySelector("#detail");
  detail.replaceChildren(el("p", "Cargando detalle..."));

  try {
    const item = await api(`/api/objetos/${encodeURIComponent(objectId)}`);
    detail.replaceChildren();

    detail.append(el("h2", "Detalle del objeto"));

    const grid = el("div", undefined, "detail-grid");
    grid.append(el("p", `Nombre: ${item.nombre}`));
    grid.append(el("p", `Categoría: ${item.categoria}`));
    grid.append(el("p", `Tipo: ${item.tipo}`));
    grid.append(el("p", `Lugar: ${item.lugar}`));
    grid.append(el("p", `Fecha del suceso: ${item.fecha_suceso}`));
    grid.append(el("p", `Estado: ${item.estado}`));
    if (item.motivo_final) {
      grid.append(el("p", `Motivo final: ${item.motivo_final}`));
    }
    detail.append(grid);

    detail.append(el("h3", "Descripción"));
    const descriptionForm = el("form");
    const descriptionLabel = el("label", "Descripción detallada");
    const descriptionInput = el("textarea");
    descriptionInput.name = "descripcion";
    descriptionInput.rows = 4;
    descriptionInput.value = item.descripcion || "";
    descriptionLabel.append(descriptionInput);
    descriptionForm.append(descriptionLabel);
    const descriptionButton = el("button", "Guardar descripción");
    descriptionButton.type = "submit";
    descriptionForm.append(descriptionButton);
    descriptionForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      try {
        const updated = await api(`/api/objetos/${encodeURIComponent(objectId)}`, {
          method: "PATCH",
          body: JSON.stringify({ descripcion: descriptionInput.value }),
        });
        await showDetail(updated.id);
        await loadObjects();
      } catch (error) {
        alert(error.message);
      }
    });
    detail.append(descriptionForm);

    detail.append(el("h3", "Cambiar estado"));
    if (item.estado === "FINALIZADO") {
      detail.append(el("p", "Este objeto ya está finalizado.", "muted"));
    } else {
      const stateForm = el("form");
      const stateLabel = el("label", "Nuevo estado");
      const stateSelect = el("select");
      stateSelect.name = "estado";

      const availableStates = item.estado === "PERDIDO"
        ? [["ENCONTRADO", "Encontrado"]]
        : [["FINALIZADO", "Finalizado"]];

      for (const [value, label] of availableStates) {
        const option = el("option", label);
        option.value = value;
        stateSelect.append(option);
      }
      stateLabel.append(stateSelect);
      stateForm.append(stateLabel);

      const reasonLabel = el("label", "Motivo final");
      reasonLabel.hidden = stateSelect.value !== "FINALIZADO";
      const reasonSelect = el("select");
      reasonSelect.name = "motivo_final";
      for (const [value, label] of [
        ["DEVUELTO", "Devuelto"],
        ["RECLAMADO", "Reclamado"],
      ]) {
        const option = el("option", label);
        option.value = value;
        reasonSelect.append(option);
      }
      reasonLabel.append(reasonSelect);
      stateForm.append(reasonLabel);

      stateSelect.addEventListener("change", () => {
        reasonLabel.hidden = stateSelect.value !== "FINALIZADO";
        reasonSelect.required = stateSelect.value === "FINALIZADO";
      });

      const stateButton = el("button", "Actualizar estado");
      stateButton.type = "submit";
      stateForm.append(stateButton);
      stateForm.addEventListener("submit", async (event) => {
        event.preventDefault();
        const payload = { estado: stateSelect.value };
        if (stateSelect.value === "FINALIZADO") {
          payload.motivo_final = reasonSelect.value;
        }
        try {
          const updated = await api(`/api/objetos/${encodeURIComponent(objectId)}/estado`, {
            method: "PATCH",
            body: JSON.stringify(payload),
          });
          await showDetail(updated.id);
          await loadObjects();
        } catch (error) {
          alert(error.message);
        }
      });
      detail.append(stateForm);
    }

    detail.append(el("h3", "Historial de estados"));
    if (!item.historial.length) {
      detail.append(el("p", "No hay cambios registrados.", "muted"));
    } else {
      const history = el("ol", undefined, "history-list");
      for (const entry of item.historial) {
        const text = `${entry.estado_anterior} → ${entry.estado_nuevo}`;
        const historyItem = el("li", text);
        if (entry.motivo_final) {
          historyItem.append(document.createTextNode(` (${entry.motivo_final})`));
        }
        historyItem.append(document.createTextNode(` - ${entry.fecha_cambio}`));
        history.append(historyItem);
      }
      detail.append(history);
    }
  } catch (error) {
    detail.replaceChildren(el("p", error.message));
  }
}

document.querySelector("#search-form").addEventListener("submit", (event) => {
  event.preventDefault();
  loadObjects();
});

loadObjects();
