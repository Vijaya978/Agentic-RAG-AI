async function ingestDocs(){

    let res = await fetch("/ingest",{
        method:"POST"
    });

    let data = await res.json();

    alert(data.message);
}

async function askQuestion(){

    let question = document.getElementById("question").value;

    addMessage("User: "+question,"user");

    let res = await fetch("/ask?question="+question);

    let data = await res.json();

    addMessage("AI: "+data.answer,"bot");

    document.getElementById("question").value="";
}


function addMessage(text,cls){

    let chat = document.getElementById("chat-box");

    let div = document.createElement("div");

    div.className="message "+cls;

    div.innerText=text;

    chat.appendChild(div);

    chat.scrollTop = chat.scrollHeight;
}