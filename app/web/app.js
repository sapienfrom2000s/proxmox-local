const form = document.getElementById("add-form");
const titleInput = document.getElementById("title");
const errorText = document.getElementById("error");
const statusText = document.getElementById("status");
const list = document.getElementById("list");

async function callApi(method, path, body) {
  const options = { method };
  if (body) {
    options.headers = { "Content-Type": "application/json" };
    options.body = JSON.stringify(body);
  }
  const response = await fetch(path, options);
  if (!response.ok) {
    throw new Error(`the server answered with error ${response.status}`);
  }
  return response;
}

function makeRow(todo) {
  const checkbox = document.createElement("input");
  checkbox.type = "checkbox";
  checkbox.checked = todo.done;
  checkbox.addEventListener("change", () =>
    change("PUT", `/todos/${todo.id}`, { title: todo.title, done: checkbox.checked }),
  );

  const title = document.createElement("span");
  title.textContent = todo.title;

  const label = document.createElement("label");
  label.append(checkbox, title);

  const button = document.createElement("button");
  button.textContent = "Delete";
  button.setAttribute("aria-label", `Delete ${todo.title}`);
  button.addEventListener("click", () => change("DELETE", `/todos/${todo.id}`));

  const row = document.createElement("li");
  row.append(label, button);
  return row;
}

function showTodos(todos) {
  todos.sort((a, b) => b.created_at.localeCompare(a.created_at));
  list.replaceChildren(...todos.map(makeRow));

  if (todos.length === 0) {
    statusText.textContent = "Nothing to do yet.";
  } else {
    statusText.textContent = `Total: ${todos.length}`;
  }
}

function showError(text) {
  errorText.textContent = text;
  errorText.hidden = text === "";
}

async function loadTodos() {
  try {
    const response = await callApi("GET", "/todos");
    showTodos(await response.json());
  } catch (error) {
    statusText.textContent = "";
    showError(`Could not load the to-dos: ${error.message}`);
  }
}

// Returns true when the change is saved.
async function change(method, path, body) {
  showError("");
  let saved = true;
  try {
    await callApi(method, path, body);
  } catch (error) {
    saved = false;
    showError(`Could not save the change: ${error.message}`);
  }
  await loadTodos();
  return saved;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const title = titleInput.value.trim();
  if (title && (await change("POST", "/todos", { title }))) {
    titleInput.value = "";
  }
});

loadTodos();
