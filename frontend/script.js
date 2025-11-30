let tasks = [];


function renderTaskList(tasksToRender, listElementId) {
    const list = document.getElementById(listElementId);
    list.innerHTML = ""; 

    if (tasksToRender && tasksToRender.length > 0) {
        tasksToRender.forEach(task => {
            const li = document.createElement("li");
            li.innerHTML = `<b>${task.title}</b> - Score: ${task.score.toFixed(2)} <br>
                          <small>Due: ${task.due_date} | Effort: ${task.estimated_hours}h | Importance: ${task.importance}/10</small>`;
            if (task.warning) {
                li.innerHTML += `<br><small style="color: red;">⚠️ ${task.warning}</small>`;
            }
            list.appendChild(li);
        });
    } else {
        list.innerHTML = "<li>No tasks to display.</li>";
    }
}

async function analyzeAndDisplay() {

    if (tasks.length === 0) {
        alert("Please add some tasks before analyzing.");
        return;
    }

    try {
        const response = await fetch("http://127.0.0.1:8000/api/tasks/analyze/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ tasks: tasks }) 
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || `Server error with status: ${response.status}`);
        }

        const data = await response.json();
        
        
        renderTaskList(data.tasks, "suggestionsList");

    } catch (error) {
        alert(`Analysis failed: ${error.message}`);
    }
}



document.getElementById("singleTaskForm").addEventListener("submit", async (e) => {
    e.preventDefault(); 

    
    const formData = new FormData(e.target);
    const newTask = {
        title: formData.get("title"),
        due_date: formData.get("due_date"),
        importance: Number(formData.get("importance")),
        estimated_hours: Number(formData.get("estimated_hours")),
        dependencies: []
    };

    
    tasks.push(newTask);
    
    
    document.getElementById("singleTaskForm").reset();
    
    
    analyzeAndDisplay();
});



document.getElementById("analyzeBulk").addEventListener("click", async () => {
    let bulkTasks = [];

    try {
        
        bulkTasks = JSON.parse(document.getElementById("bulkTasks").value);
    } catch (e) {
        alert("Invalid JSON! Please check your input.");
        return;
    }

    tasks = bulkTasks;
    
    analyzeAndDisplay();

function sortTasks(taskList, type) {
    const t = [...taskList];

    switch (type) {
        case "score-high":
            return t.sort((a, b) => b.score - a.score);

        case "score-low":
            return t.sort((a, b) => a.score - b.score);

        case "importance-high":
            return t.sort((a, b) => b.importance - a.importance);

        case "importance-low":
            return t.sort((a, b) => a.importance - b.importance);

        case "due-soon":
            return t.sort((a, b) => new Date(a.due_date) - new Date(b.due_date));

        case "due-late":
            return t.sort((a, b) => new Date(b.due_date) - new Date(a.due_date));

        case "a-z":
            return t.sort((a, b) => a.title.localeCompare(b.title));

        case "z-a":
            return t.sort((a, b) => b.title.localeCompare(a.title));

        default:
            return taskList;
    }
}


document.getElementById("sortOptions").addEventListener("change", () => {
    const type = document.getElementById("sortOptions").value;

    
    if (!lastAnalyzedTasks || lastAnalyzedTasks.length === 0) return;

    const sorted = sortTasks(lastAnalyzedTasks, type);
    renderTaskList(sorted, "suggestionsList");
});


let lastAnalyzedTasks = [];


async function analyzeAndDisplay() {
    if (tasks.length === 0) {
        alert("Please add some tasks before analyzing.");
        return;
    }

    try {
        const response = await fetch("http://127.0.0.1:8000/api/tasks/analyze/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ tasks })
        });

        if (!response.ok) throw new Error("Server error");

        const data = await response.json();
        lastAnalyzedTasks = data.tasks;  

        renderTaskList(lastAnalyzedTasks, "suggestionsList");

    } catch (error) {
        alert(`Analysis failed: ${error.message}`);
    }
}

});
