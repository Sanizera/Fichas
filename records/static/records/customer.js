import {
  closeModals,
  populateForm,
  qs,
  qsa,
  openModal,
  handleButtons,
  handleDeleteButtons,
} from "./functions.js";

document.addEventListener("DOMContentLoaded", () => {
  handleButtons();
  const save_buttons = qsa(".save-btn");
  save_buttons.forEach((button) => {
    button.addEventListener("click", (e) => {
      e.preventDefault();

      button.disabled = true;
      const form = button.closest("form");
      const formData = new FormData(form);
      const data = Object.fromEntries(formData.entries());
      const type = button.dataset.type;
      const customerId = button.dataset.customerid;
      data.fieldtype = type;

      handleSave(customerId, data, formData, button);
    });
  });

  const lists = qsa(".list-ul");
  lists.forEach((list) => {
    list.addEventListener("click", (e) => {
      const item = e.target.closest(".listing-item");
      if (!item) return;

      const data = item.dataset;
      let modal, form;

      switch (data.itemtype) {
        case "med":
          modal = qs("#med-modal");
          break;
        case "surg":
          modal = qs("#surg-modal");
          break;
        case "inj":
          modal = qs("#inj-modal");
          break;
        case "comp":
          modal = qs("#comp-modal");
          break;
      }
      form = modal.querySelector("form");
      openModal(modal.id, "VIEW");
      populateForm(form, data);
      handleDeleteButtons();
    });
  });
});

function handleSave(customerId, data, formData, button) {
  fetch(`/customer/${customerId}/add/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-CSRFToken": formData.get("csrfmiddlewaretoken"),
    },
    body: JSON.stringify(data),
  })
    .then((response) => response.json())
    .then((result) => {
      const div = qs(`#${button.dataset.type}`);
      const ul = div.querySelector("ul");

      data = result.item;
      console.log(data);

      if (result.mode === "created") {
        console.log("response:", result);

        const newli = createListing(data);
        newli.classList.add("listing-item");
        ul.append(newli);
      } else if (result.mode === "updated") {
        const li = qs(`[data-id="${data.id}"]`);
        const newli = createListing(data);

        li.replaceWith(newli);
      }
      closeModals();
      button.disabled = false;
    })
    .catch((err) => {
      console.log(err);
      button.disabled = false;
    });
}

function createListing(data) {
  const el = document.createElement("div");
  el.classList.add("listing-item");

  el.dataset.id = data.id;

  switch (data.type) {
    case "medication":
      el.dataset.itemtype = "med";
      el.dataset.name = data.name;
      el.dataset.duration = data.duration;
      el.dataset.notes = data.notes;
      break;

    case "surgery":
      el.dataset.itemtype = "surg";
      el.dataset.name = data.name;
      el.dataset.duration = data.duration;
      el.dataset.notes = data.notes;
      break;

    case "injury":
      el.dataset.itemtype = "inj";
      el.dataset.injtype = data.injtype;
      el.dataset.duration = data.duration;
      el.dataset.details = data.details;
      el.dataset.notes = data.notes;
      break;

    case "complaint":
      el.dataset.itemtype = "comp";
      el.dataset.title = data.title;
      el.dataset.description = data.description;
      el.dataset.intensity = data.intensity;
      el.dataset.started_at = data.started_at;
      el.dataset.notes = data.notes;
      break;
  }

  const strong = document.createElement("strong");
  strong.textContent = data.name || data.title || data.injtype;

  const span = document.createElement("span");
  span.textContent = data.duration || data.started_at || "";

  el.append(strong, span);

  return el;
}
