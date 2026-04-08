export function closeModals() {
  qsa(".modal").forEach((i) => {
    i.style.display = "none";
    i.parentElement.style.display = "none";
  });
}

export function populateForm(form, data) {
  Object.keys(data).forEach((key) => {
    const field = form.querySelector(`[name="${key}"]`);
    if (!field) return;

    if (field.type === "checkbox") {
      field.checked =
        data[key] === "True" || data[key] === true || data[key] === "true";
    } else {
      field.value = data[key];
    }
  });
}

export function openModal(modal_id, mode = "EDIT", data = null) {
  const modal = qs(`#${modal_id}`);
  const form = modal.querySelector("form");
  const fields = form.querySelectorAll("input, textarea, select");

  const save_btn = form.querySelector(".save-btn");
  const edit_button = modal.querySelector(".edit-btn");
  const delete_button = modal.querySelector(".delete-btn");

  if (edit_button) edit_button.style.display = "none";
  if (delete_button) delete_button.style.display = "none";
  if (save_btn) save_btn.style.display = "block";

  fields.forEach((field) => (field.disabled = false));

  if (data) {
    populateForm(form, data);
  }
  if (mode == "VIEW") {
    fields.forEach((field) => {
      field.disabled = true;
    });

    save_btn.style.display = "none";
    edit_button.style.display = "block";
    delete_button.style.display = "block";
  } else if (mode == "CREATE") {
    form.querySelector('[name="id"]').value = null;
    form.reset();
  }

  modal.style.display = "block";
  modal.parentElement.style.display = "flex";
}

export function toggleDisplayFlex(elements) {
  for (let element of elements) {
    if (element.style.display == "flex" || element.style.display == "") {
      element.style.display = "none";
    } else if (element.style.display == "none") {
      element.style.display = "flex";
    }
  }
}

export function toggleDisplayBlock(elements) {
  for (let element of elements) {
    if (element.style.display == "block" || element.style.display == "") {
      element.style.display = "none";
    } else if (element.style.display == "none") {
      element.style.display = "block";
    }
  }
}
export function handleEditBtn() {
  const edit_buttons = qsa(".edit-btn");
  edit_buttons.forEach((button) => {
    button.addEventListener("click", () => {
      let modal = button.parentElement;
      openModal(modal.id);
    });
  });
}
export function handleCloseBtn() {
  const close_buttons = qsa(".close-btn");
  close_buttons.forEach((button) => {
    button.addEventListener("click", () => {
      closeModals();
    });
  });
}

export function handleAddBtn() {
  const add_buttons = qsa(".add-btn");
  add_buttons.forEach((button) => {
    button.addEventListener("click", () => {
      const modal = button.dataset.modal;
      openModal(modal, "CREATE");
    });
  });
}

export function handleDeleteButtons() {
  const delete_buttons = qsa(".delete-btn");
  delete_buttons.forEach((button) => {
    const form = button.parentElement.querySelector("form");
    const item_type = button.dataset.itemtype;
    const csrftoken = form.querySelector("[name='csrfmiddlewaretoken']").value;

    button.addEventListener("click", () => {
      const item_id = form.querySelector("[name='id']").value;
      deleteItem(item_type, item_id, csrftoken);
    });
  });
}

export function handleButtons() {
  handleAddBtn();
  handleCloseBtn();
  handleEditBtn();
}

export function deleteItem(item_type, item_id, csrftoken) {
  fetch(`/delete_item/${item_type}/${item_id}/`, {
    method: "DELETE",
    headers: {
      "X-CSRFToken": csrftoken,
      "Content-Type": "application/json",
    },
  })
    .then((response) => response.json())
    .then((result) => {
      if (result.success == true) {
        const el = qs(`[data-itemtype="${item_type}"][data-id="${item_id}"]`);
        el.remove();
        closeModals();
      }
      console.log(result);
    });
}

export const qsa = (el) => document.querySelectorAll(el);
export const qs = (el) => document.querySelector(el);
export const create = (el) => document.createElement(el);
