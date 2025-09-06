// static/js/script.js

// Pega os elementos do HTML que vamos precisar manipular
const slider = document.getElementById('temp-slider');
const temperaturaValor = document.getElementById('temperatura-valor');
const ventiladorStatus = document.getElementById('ventilador-status');
const led = document.getElementById('led');

// Função assíncrona para enviar a temperatura para o Flask e receber a resposta
async function atualizarStatus(temperatura) {
    try {
        // Usa a função fetch() para fazer uma requisição POST para o servidor
        const response = await fetch('/update_status', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            // Converte a temperatura para JSON
            body: JSON.stringify({ temperatura: temperatura })
        });
        
        // Converte a resposta do servidor para um objeto JSON
        const data = await response.json();

        // Atualiza os elementos na página com os dados recebidos
        temperaturaValor.textContent = `Temperatura: ${temperatura.toFixed(1)} °C`;
        ventiladorStatus.textContent = `Ventilador: ${data.status_ventilador}`;
        ventiladorStatus.style.color = data.cor_ventilador;
        led.style.backgroundColor = data.cor_led;

    } catch (error) {
        console.error('Erro ao atualizar status:', error);
    }
}

// Adiciona um "ouvinte de evento" para detectar quando o slider muda
slider.addEventListener('input', (event) => {
    const temperatura = parseFloat(event.target.value);
    atualizarStatus(temperatura);
});

// Atualiza o status inicial quando a página carrega
// Isso garante que os valores do slider e da página estejam sincronizados
atualizarStatus(parseFloat(slider.value));