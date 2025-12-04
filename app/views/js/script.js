console.log("Tabela existe?", document.querySelector("table"));

const select = document.getElementById("produtoSelect");
if (select) {
    select.addEventListener("change", function () {
        const preco = this.options[this.selectedIndex].getAttribute("data-preco");
        document.getElementById("preco").value = preco;
    })
}

// procura todas as colunas do header
const headers = document.querySelectorAll("table thead th");

// encontra a coluna "Status_validade"
let statusIndex = -1;

headers.forEach((th, index) => {
    if (th.textContent.trim().toLowerCase() === "status_validade".toLowerCase()) {
        statusIndex = index;
    }
});

// se a coluna não existir → não faz nada
if (statusIndex === -1) {
    console.log("Coluna 'Status_validade' não encontrada — ignorando.");
} else {
    const rows = document.querySelectorAll("table tbody tr");

    rows.forEach(row => {
        const status = row.children[4].textContent.trim();
        if (status !== "Dentro da Validade") {
            row.classList.add("fora-da-validade");
        }
    });
}





