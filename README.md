#  SERS - Space Mission Control & Telemetry

## Sobre o Projeto
Este projeto foi desenvolvido para a Global Solution (SERS - Soluções em Energias Renováveis e Sustentáveis) do curso de Ciência da Computação. 

Trata-se de um sistema inteligente de monitoramento para missões espaciais experimentais. A aplicação recebe, interpreta e exibe dados simulados de telemetria, aplicando conceitos de eficiência energética, sustentabilidade e inteligência artificial básica para a tomada de decisões autônomas em tempo real.

##  Objetivos e Funcionalidades
- **Monitoramento em Tempo Real:** Captura de dados vitais como temperatura do reator, nível de bateria, geração de painéis solares e status de comunicação.
- **Eficiência e Sustentabilidade:** Algoritmos de economia de energia que priorizam módulos essenciais em momentos de baixa geração solar.
- **Tomada de Decisão Automatizada:** Respostas imediatas a situações críticas sem intervenção humana.

##  Matriz de Decisão (IA Básica)
O sistema opera baseado na seguinte lógica de contingência:

| Parâmetro | Condição Crítica | Ação Autônoma do Sistema |
| :--- | :--- | :--- |
| **Bateria** | `< 25%` | Desliga o Laboratório de Pesquisa e entra em modo de economia de energia. |
| **Temperatura** | `> 80°C` | Aciona o resfriamento de emergência em potência máxima e reduz a carga de processamento. |
| **Comunicação** | `0% (Sem sinal)` | Inicia protocolo autônomo e reorienta antenas para o vetor terrestre conhecido. |
| **Geração Solar**| `Estável (> 50 kW)`| Reativa módulos não-essenciais desligados anteriormente. |

##  Como Executar
1. Clone este repositório:
   ```bash
   git clone https://github.com/pedroyoshikadogarcia/FIAP-GS-EcoSpace-AI
   ```

2. Instale a biblioteca de estilização do terminal:
   ```bash
   pip install colorama
   ```
3. Execute o script principal:
   ```bash
   python main.py
   ```
   ## Demonstração (YouTube)
   Confira o pitch e o sistema em funcionamento no nosso vídeo de apresentação:

   ## Integrantes da Equipe
   - Pedro Andreassa Zamai RM:569318
   - Pedro Yoshikado Garcia RM: 570449
   - Thiago Maluf Hofmann RM: 569852
