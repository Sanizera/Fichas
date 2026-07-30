import {
  closeModals,
  create,
  handleAddBtn,
  handleButtons,
  handleCloseBtn,
  handleDeleteButtons,
  openModal,
  qs,
  qsa,
} from "./functions.js";

document.addEventListener("DOMContentLoaded", () => {
  handleButtons();
  handleDeleteButtons();

  const save_button = qs(".save-btn");

  save_button.addEventListener("click", (e) => {
    e.preventDefault();

    save_button.disabled = true;
    const form = save_button.closest("form");
    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());
    const type = save_button.dataset.type;
    const customerId = save_button.dataset.customerid;
    data.fieldtype = type;

    handleSave(customerId, data, formData, save_button);
  });

  const appointments = qs(".appointments");
  appointments.addEventListener("click", (e) => {
    const item = e.target.closest(".appointment");
    if (!item) return;
    const data = item.dataset;
    save_button.dataset.customerid = data.customer;
    openModal("appointment-modal", "VIEW", data);
  });

  function handleSave(customerId, data, formData, button) {

    fetch(`/customer/${data.customer}/new_appointment`, {
      method: "POST",
      headers: {
        "X-CSRFToken": data.csrfmiddlewaretoken,
      },
      // body: JSON.stringify(data),
      body: formData
    })
      .then((response) => {
        if (!response.ok) {
          return response.json().then((err) => {
            throw err;
          });
        }
        return response.json();
      })
      .then((result) => {
        data = result.item;
        console.log(data)
        const grid = qs(".appointments");
        const newdiv = buildAppointment(data);

        if (result.mode === "created") {
          grid.append(newdiv);
        } else if (result.mode === "updated") {
          const div = grid.querySelector(`[data-id="${data.id}"]`);
          div.replaceWith(newdiv);
        }
        button.disabled = false;
        closeModals();
      })
      .catch((err) => {
        console.log(err);
        button.disabled = false;
      });
  }
  function buildAppointment(data) {
    console.log(data);
    const div = create("div");
    div.classList.add("appointment");
    div.dataset.itemtype = "appointment";
    console.log(data);
    let dataset_keys = [
      "customer",
      "date",
      "start_time",
      "end_time",
      "service",
      "status",
      "notes",
      "id",
    ];
    for (let i of dataset_keys) {
      div.dataset[i] = data[i];
    }

    // Create appointment header
    const header = create("div");
    header.classList.add("appointment-header");

    const customerName = create("h3");
    customerName.textContent = data.customer_name;

    const date = create("span");
    date.textContent = data.date;

    header.append(customerName, date);

    // Create appointment body

    const body = create("div");
    body.classList.add("appointment-body");

    const start_time = create("span");
    start_time.textContent = `Start time: ${data.start_time}`;

    const service = create("span");
    service.textContent = `Service: ${data.service}`;

    const status = create("span");
    status.textContent = `Status: ${data.status}`;

    body.append(start_time, service, status);

    // Assembly final div

    div.append(header, body);
    return div;
  }
});
