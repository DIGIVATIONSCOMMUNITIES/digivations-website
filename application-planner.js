(function () {
  "use strict";

  var appStatuses = ["considering", "researching", "preparing", "submitted", "waiting", "decided"];
  var appTypes = ["graduate", "professional"];
  var plan = [];
  var editingId = null;
  var domIdSequence = 0;
  var form = document.getElementById("application-form");
  var list = document.getElementById("application-list");
  var empty = document.getElementById("empty-plan");
  var status = document.getElementById("planner-status");
  var statuses = {
    considering: "Considering",
    researching: "Researching",
    preparing: "Preparing",
    submitted: "Submitted",
    waiting: "Waiting for a decision",
    decided: "Decision received"
  };
  var types = {graduate: "Graduate school", professional: "Professional school"};

  function makeId() {
    if (window.crypto && typeof window.crypto.randomUUID === "function") {
      return window.crypto.randomUUID();
    }
    return "plan-" + Date.now() + "-" + Math.random().toString(36).slice(2);
  }

  function announce(message) {
    status.textContent = message;
  }

  function element(tag, text, className) {
    var node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  function setFormValues(application) {
    form.elements.schoolName.value = application.schoolName;
    form.elements.program.value = application.program;
    form.elements.type.value = application.type;
    form.elements.status.value = application.status;
    form.elements.deadline.value = application.deadline;
    form.elements.notes.value = application.notes;
  }

  function resetForm() {
    form.reset();
    editingId = null;
    document.getElementById("application-form-title").textContent = "Add a school and application";
    document.getElementById("save-application").textContent = "Add application";
    document.getElementById("cancel-edit").hidden = true;
  }

  function dateLabel(date) {
    return date || "Not entered";
  }

  function renderTask(application, task) {
    var row = element("li", undefined, "task-row");
    var toggleLabel = element("label", undefined, "task-toggle");
    var toggle = document.createElement("input");
    toggle.type = "checkbox";
    toggle.checked = task.complete;
    toggle.dataset.action = "toggle-task";
    toggle.dataset.applicationId = application.id;
    toggle.dataset.taskId = task.id;
    toggleLabel.appendChild(toggle);
    toggleLabel.appendChild(document.createTextNode(" Complete"));
    row.appendChild(toggleLabel);

    var editForm = element("form", undefined, "task-edit-form");
    editForm.dataset.action = "edit-task";
    editForm.dataset.applicationId = application.id;
    editForm.dataset.taskId = task.id;

    var titleId = "task-title-" + (++domIdSequence);
    var titleLabel = element("label", "Task", "small");
    titleLabel.htmlFor = titleId;
    var titleInput = document.createElement("input");
    titleInput.id = titleId;
    titleInput.name = "title";
    titleInput.type = "text";
    titleInput.required = true;
    titleInput.maxLength = 160;
    titleInput.value = task.title;

    var dueId = "task-due-" + (++domIdSequence);
    var dueLabel = element("label", "Task deadline", "small");
    dueLabel.htmlFor = dueId;
    var dueInput = document.createElement("input");
    dueInput.id = dueId;
    dueInput.name = "dueDate";
    dueInput.type = "date";
    dueInput.value = task.dueDate;

    var save = element("button", "Save task", "btn");
    save.type = "submit";
    var remove = element("button", "Delete task", "btn ghost planner-ghost");
    remove.type = "button";
    remove.dataset.action = "delete-task";
    remove.dataset.applicationId = application.id;
    remove.dataset.taskId = task.id;
    editForm.appendChild(titleLabel);
    editForm.appendChild(titleInput);
    editForm.appendChild(dueLabel);
    editForm.appendChild(dueInput);
    editForm.appendChild(save);
    editForm.appendChild(remove);
    row.appendChild(editForm);
    return row;
  }

  function renderApplication(application) {
    var card = element("article", undefined, "application-card");
    card.appendChild(element("h3", application.schoolName));
    card.appendChild(element("p", application.program, "application-program"));
    card.appendChild(element("p", types[application.type] + " · " + statuses[application.status]));
    card.appendChild(element("p", "Deadline to verify with the school: " + dateLabel(application.deadline)));
    if (application.notes) {
      card.appendChild(element("p", "Notes: " + application.notes));
    }

    var actions = element("div", undefined, "application-actions");
    var edit = element("button", "Edit application", "btn");
    edit.type = "button";
    edit.dataset.action = "edit-application";
    edit.dataset.applicationId = application.id;
    var remove = element("button", "Delete application", "btn ghost planner-ghost");
    remove.type = "button";
    remove.dataset.action = "delete-application";
    remove.dataset.applicationId = application.id;
    actions.appendChild(edit);
    actions.appendChild(remove);
    card.appendChild(actions);

    card.appendChild(element("h4", "Tasks"));
    var tasks = element("ul", undefined, "task-list");
    application.tasks.forEach(function (task) {
      tasks.appendChild(renderTask(application, task));
    });
    card.appendChild(tasks);

    var addTask = element("form", undefined, "add-task-form");
    addTask.dataset.action = "add-task";
    addTask.dataset.applicationId = application.id;
    var titleId = "new-task-" + (++domIdSequence);
    var titleLabel = element("label", "Add a task", "small");
    titleLabel.htmlFor = titleId;
    var title = document.createElement("input");
    title.id = titleId;
    title.name = "title";
    title.type = "text";
    title.maxLength = 160;
    title.required = true;
    var dueId = "new-task-due-" + (++domIdSequence);
    var dueLabel = element("label", "Task deadline (optional)", "small");
    dueLabel.htmlFor = dueId;
    var due = document.createElement("input");
    due.id = dueId;
    due.name = "dueDate";
    due.type = "date";
    var add = element("button", "Add task", "btn");
    add.type = "submit";
    addTask.appendChild(titleLabel);
    addTask.appendChild(title);
    addTask.appendChild(dueLabel);
    addTask.appendChild(due);
    addTask.appendChild(add);
    card.appendChild(addTask);
    return card;
  }

  function updateSummary() {
    var tasks = plan.flatMap(function (entry) { return entry.tasks; });
    var done = tasks.filter(function (task) { return task.complete; }).length;
    var dates = plan.filter(function (entry) { return entry.deadline && entry.status !== "decided" && entry.status !== "submitted" && entry.status !== "waiting"; }).map(function (entry) { return entry.deadline; });
    tasks.forEach(function (task) { if (!task.complete && task.dueDate) dates.push(task.dueDate); });
    dates.sort();
    document.getElementById("plan-summary").textContent = plan.length + " applications | " + done + " of " + tasks.length + " tasks complete | Earliest outstanding entered deadline: " + (dates[0] || "None");
  }

  function render() {
    var filterStatus = document.getElementById("filter-status").value;
    var filterType = document.getElementById("filter-type").value;
    var query = document.getElementById("filter-search").value.trim().toLocaleLowerCase();
    var visible = plan.filter(function (application) {
      return (filterStatus === "all" || application.status === filterStatus)
        && (filterType === "all" || application.type === filterType)
        && (!query || (application.schoolName + " " + application.program).toLocaleLowerCase().includes(query));
    });

    domIdSequence = 0;
    updateSummary();
    list.replaceChildren();
    visible.forEach(function (application) {
      list.appendChild(renderApplication(application));
    });
    empty.hidden = plan.length > 0;
    if (plan.length > 0 && visible.length === 0) {
      list.appendChild(element("p", "No applications match these filters.", "small"));
    }
  }

  function byId(id) {
    return plan.find(function (application) {
      return application.id === id;
    });
  }

  function byTask(application, id) {
    return application.tasks.find(function (task) {
      return task.id === id;
    });
  }

  function isDate(value) {
    if (value === "") return true;
    if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
    var parts = value.split("-").map(Number);
    var date = new Date(Date.UTC(parts[0], parts[1] - 1, parts[2]));
    return date.getUTCFullYear() === parts[0]
      && date.getUTCMonth() === parts[1] - 1
      && date.getUTCDate() === parts[2];
  }

  function importApplication(item, ids) {
    if (!item || typeof item !== "object" || Array.isArray(item)) throw new Error("An application entry is invalid.");
    if (typeof item.id !== "string" || !item.id || item.id.length > 100 || ids.has(item.id)) {
      throw new Error("Application IDs must be unique non-empty text.");
    }
    if (typeof item.schoolName !== "string" || !item.schoolName.trim() || item.schoolName.length > 160) {
      throw new Error("Each application needs a school name of 160 characters or fewer.");
    }
    if (typeof item.program !== "string" || !item.program.trim() || item.program.length > 160) {
      throw new Error("Each application needs a program name of 160 characters or fewer.");
    }
    if (!appTypes.includes(item.type) || !appStatuses.includes(item.status)) {
      throw new Error("An application has an unsupported type or status.");
    }
    if (typeof item.deadline !== "string" || !isDate(item.deadline)) {
      throw new Error("Application deadlines must be blank or valid YYYY-MM-DD dates.");
    }
    if (typeof item.notes !== "string" || item.notes.length > 1000) {
      throw new Error("Application notes must be text of 1,000 characters or fewer.");
    }
    if (!Array.isArray(item.tasks) || item.tasks.length > 200) {
      throw new Error("Each application can have at most 200 tasks.");
    }
    ids.add(item.id);
    var taskIds = new Set();
    var tasks = item.tasks.map(function (task) {
      if (!task || typeof task !== "object" || Array.isArray(task)
          || typeof task.id !== "string" || !task.id || task.id.length > 100 || taskIds.has(task.id)
          || typeof task.title !== "string" || !task.title.trim() || task.title.length > 160
          || typeof task.dueDate !== "string" || !isDate(task.dueDate)
          || typeof task.complete !== "boolean") {
        throw new Error("A task is invalid. Check its unique ID, title, deadline and completion state.");
      }
      taskIds.add(task.id);
      return {id: task.id, title: task.title, dueDate: task.dueDate, complete: task.complete};
    });
    return {
      id: item.id,
      schoolName: item.schoolName,
      program: item.program,
      type: item.type,
      status: item.status,
      deadline: item.deadline,
      notes: item.notes,
      tasks: tasks
    };
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    if (!form.reportValidity()) return;
    var data = new FormData(form);
    var schoolName = String(data.get("schoolName")).trim();
    var program = String(data.get("program")).trim();
    if (!schoolName || !program) {
      announce("Enter a school name and program, not only spaces.");
      return;
    }
    var application = {
      id: editingId || makeId(),
      schoolName: schoolName,
      program: program,
      type: String(data.get("type")),
      status: String(data.get("status")),
      deadline: String(data.get("deadline")),
      notes: String(data.get("notes")).trim(),
      tasks: editingId ? byId(editingId).tasks : []
    };
    if (editingId) {
      plan = plan.map(function (entry) {
        return entry.id === editingId ? application : entry;
      });
      announce("Application updated in this tab.");
    } else {
      if (plan.length >= 250) {
        announce("This plan already has the maximum of 250 applications.");
        return;
      }
      plan.push(application);
      announce("Application added in this tab.");
    }
    resetForm();
    render();
  });

  document.getElementById("cancel-edit").addEventListener("click", function () {
    resetForm();
    announce("Application edit cancelled.");
  });

  ["filter-status", "filter-type", "filter-search"].forEach(function (id) {
    document.getElementById(id).addEventListener("input", render);
    document.getElementById(id).addEventListener("change", render);
  });

  list.addEventListener("click", function (event) {
    var button = event.target.closest("button[data-action]");
    if (!button) return;
    var application = byId(button.dataset.applicationId);
    if (!application) return;
    if (button.dataset.action === "edit-application") {
      editingId = application.id;
      setFormValues(application);
      document.getElementById("application-form-title").textContent = "Edit school and application";
      document.getElementById("save-application").textContent = "Save application";
      document.getElementById("cancel-edit").hidden = false;
      form.scrollIntoView({behavior: "smooth", block: "start"});
      form.elements.schoolName.focus();
    } else if (button.dataset.action === "delete-application") {
      plan = plan.filter(function (entry) {
        return entry.id !== application.id;
      });
      if (editingId === application.id) resetForm();
      announce("Application and its tasks deleted from this tab.");
      render();
    } else if (button.dataset.action === "delete-task") {
      application.tasks = application.tasks.filter(function (task) {
        return task.id !== button.dataset.taskId;
      });
      announce("Task deleted from this tab.");
      render();
    }
  });

  list.addEventListener("change", function (event) {
    var toggle = event.target.closest('input[data-action="toggle-task"]');
    if (!toggle) return;
    var application = byId(toggle.dataset.applicationId);
    var task = application && byTask(application, toggle.dataset.taskId);
    if (!task) return;
    task.complete = toggle.checked;
    updateSummary();
    announce("Task status updated in this tab.");
  });

  list.addEventListener("submit", function (event) {
    var taskForm = event.target.closest("form[data-action]");
    if (!taskForm) return;
    event.preventDefault();
    if (!taskForm.reportValidity()) return;
    var application = byId(taskForm.dataset.applicationId);
    if (!application) return;
    var data = new FormData(taskForm);
    var title = String(data.get("title")).trim();
    if (!title) {
      announce("Enter a task title, not only spaces.");
      return;
    }
    if (taskForm.dataset.action === "add-task") {
      if (application.tasks.length >= 200) {
        announce("This application already has the maximum of 200 tasks.");
        return;
      }
      application.tasks.push({
        id: makeId(),
        title: title,
        dueDate: String(data.get("dueDate")),
        complete: false
      });
      announce("Task added in this tab.");
    } else if (taskForm.dataset.action === "edit-task") {
      var task = byTask(application, taskForm.dataset.taskId);
      if (!task) return;
      task.title = title;
      task.dueDate = String(data.get("dueDate"));
      announce("Task updated in this tab.");
    }
    render();
  });

  document.getElementById("export-plan").addEventListener("click", function () {
    var contents = JSON.stringify({schemaVersion: 1, applications: plan}, null, 2);
    var url = URL.createObjectURL(new Blob([contents], {type: "application/json"}));
    var link = document.createElement("a");
    link.href = url;
    link.download = "digivations-application-plan.json";
    link.click();
    window.setTimeout(function () {
      URL.revokeObjectURL(url);
    }, 1000);
    announce("Plan exported to a file on your device.");
  });

  var fileInput = document.getElementById("import-plan-file");
  document.getElementById("import-plan-button").addEventListener("click", function () {
    fileInput.click();
  });

  fileInput.addEventListener("change", function () {
    var file = fileInput.files && fileInput.files[0];
    if (!file) return;
    if (file.size > 16777216) {
      announce("Import failed: choose a JSON file smaller than 16 MB.");
      fileInput.value = "";
      return;
    }
    file.text().then(function (text) {
      var data = JSON.parse(text);
      if (!data || data.schemaVersion !== 1 || !Array.isArray(data.applications) || data.applications.length > 250) {
        throw new Error("Choose a DIGIVATIONS planner JSON file with at most 250 applications.");
      }
      var ids = new Set();
      var imported = data.applications.map(function (application) {
        return importApplication(application, ids);
      });
      if (plan.length && !window.confirm("Replace the current plan with this backup? Export the current plan first if needed.")) {
        announce("Import cancelled; current plan retained.");
        return;
      }
      plan = imported;
      resetForm();
      render();
      announce("Plan imported in this tab. Verify all deadlines with the schools.");
    }).catch(function (error) {
      announce("Import failed: " + error.message);
    }).finally(function () {
      fileInput.value = "";
    });
  });

  document.getElementById("clear-plan").addEventListener("click", function () {
    if (!plan.length || window.confirm("Clear all applications and tasks from this tab? Export a backup first if needed.")) {
      plan = [];
      resetForm();
      render();
      announce("Plan cleared from this tab.");
    }
  });

  render();
})();
