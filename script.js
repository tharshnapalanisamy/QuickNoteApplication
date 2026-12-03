async function saveNote() {

    // Get the note from the text box
    let note = document.getElementById("note").value;

    // Check whether the note is empty
    if (note.trim() === "") {
        alert("Please enter a note");
        return;
    }

    // Send note to Python backend
    let response = await fetch("/save", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ note: note })
    });

    if (!response.ok) {
        alert("Unable to save note");
        return;
    }

    alert("Note saved successfully!");

    // Clear the text box
    document.getElementById("note").value = "";

    // Display saved notes
    loadNotes();
}


// Function to display saved notes
async function loadNotes() {

    let response = await fetch("/notes");

    let data = await response.json();

    let notesDiv = document.getElementById("notes");

    notesDiv.innerHTML = "";

    data.forEach(function(item) {

        let p = document.createElement("p");

        p.textContent = item[1];

        notesDiv.appendChild(p);

    });
}


// Load notes when page opens
loadNotes();