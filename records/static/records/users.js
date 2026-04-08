import {
  qs,
  qsa,
  populateForm,
  openModal,
  handleCloseBtn,
  closeModals,
} from "./functions.js";

function editUser(id, form) {
  const formData = new FormData(form);
  const data = Object.fromEntries(formData.entries());

  data.is_approved = form.querySelector("[name='is_approved']").checked;
  data.is_superuser = form.querySelector("[name='is_superuser").checked;
  data.is_staff = form.querySelector("[name='is_staff").checked;

  return fetch(`/accounts/edit_user/${id}/`, {
    method: "PUT",
    headers: {
      "X-CSRFToken": formData.get("csrfmiddlewaretoken"),
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });
}

document.addEventListener("DOMContentLoaded", () => {
  const users_container = qs(".users-container");

  const active_users = users_container.querySelector(".active-users");
  const pending_users = users_container.querySelector(".pending-users");

  // Tab switching
  const tabButtons = qsa(".tab-btn");
  const tabContents = qsa(".tab-content");

  tabButtons.forEach((button) => {
    button.addEventListener("click", () => {
      // Remove active class from all buttons
      tabButtons.forEach((btn) => btn.classList.remove("active"));
      // Add active class to clicked button
      button.classList.add("active");

      // Hide all tab contents
      tabContents.forEach((content) => (content.style.display = "none"));

      // Show the corresponding tab content
      const tabId = button.getAttribute("data-tab");
      const targetTab = qs(`#${tabId}-tab`);
      if (targetTab) {
        targetTab.style.display = "block";
      }
    });
  });

  users_container.addEventListener("click", (e) => {
    try {
      const user_card = e.target.closest(".user-card");
      const data = user_card.dataset;
      openModal("modal", "EDIT", data);
      const save_btn = qs(".save-btn");
      const form = save_btn.closest("form");

      save_btn.addEventListener("click", (e) => {
        const id = data.id;
        editUser(id, form)
          .then((response) => response.json())
          .then((result) => {
            console.log(result);

            user_card.dataset.is_approved = result.is_approved;
            user_card.dataset.is_superuser = result.is_superuser;
            user_card.dataset.is_staff = result.is_staff;

            if (result.is_approved) {
              user_card.remove();

              try {
                const p1 = qs("#active-p");
                p1.remove();
              } catch {}
              active_users.append(user_card);
            } else {
              user_card.remove();

              try {
                const p2 = qs("#pending-p");
                p2.remove();
              } catch {}
              pending_users.append(user_card);
            }
            closeModals();
          });
      });
    } catch (err) {
      return;
    }
  });
  handleCloseBtn();
});
