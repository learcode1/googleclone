
const puxar = document.getElementById("avancar");
function env() {
    const valor = document.getElementById('em').value
    if (valor.trim() === "") { 
        alert("O campo não pode estar vazio!"); 
    } else if (!valor.includes("@gmail.com")) {
        alert("O e-mail precisa ser do Gmail!")
    } else { 
        window.location.href = "/senha/index.html"
    }}