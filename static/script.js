let session_id = "";

async function uploadResume(){

    const fileInput =
    document.getElementById("resumeFile");

    const formData =
    new FormData();

    formData.append(
        "file",
        fileInput.files[0]
    );

    const response =
    await fetch(
        "/upload",
        {
            method:"POST",
            body:formData
        }
    );

    const data =
    await response.json();

    session_id =
    data.session_id;

    document.getElementById(
        "analysis"
    ).innerHTML =
    `<pre>${data.analysis}</pre>`;
}

async function sendMessage(){

    let message =
    document.getElementById(
        "message"
    ).value;

    const formData =
    new FormData();

    formData.append(
        "session_id",
        session_id
    );

    formData.append(
        "message",
        message
    );

    const response =
    await fetch(
        "/chat",
        {
            method:"POST",
            body:formData
        }
    );

    const data =
    await response.json();

    document.getElementById(
        "chatbox"
    ).innerHTML +=
    `<div class='user'>${message}</div>
     <div class='bot'>${data.response}</div>`;
}