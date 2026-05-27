import random
import time
from datetime import datetime
from colorama import Fore, Style, init

init(autoreset=True)


class MissaoEspacialSERS:
    def __init__(self):
        self.modulos = {
            "Suporte de Vida": True,
            "Painel Solar Primario": True,
            "Painel Solar Secundario": True,
            "Comunicações": True,
            "Laboratorio Pesquisa": True
        }

        self.limite_temp_max = 80.0
        self.limite_energia_min = 25.0

    def gerar_telemetria(self):
        return {
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "temperatura": round(random.uniform(20.0, 95.0), 1),
            "energia_bateria": round(random.uniform(10.0, 100.0), 1),
            "geracao_solar": round(random.uniform(0.0, 120.0), 1),  # em kW
            "sinal_comunicacao": random.choice([100, 85, 40, 0])  # % de conexão
        }

    def processar_ia_basica(self, dados):
        alertas = []
        acoes = []

        if dados["energia_bateria"] < self.limite_energia_min:
            alertas.append(f"[ALERTA CRÍTICO] Bateria baixa ({dados['energia_bateria']}%).")
            if self.modulos["Laboratorio Pesquisa"]:
                self.modulos["Laboratorio Pesquisa"] = False
                acoes.append("[DECISÃO] Laboratório desligado. Modo de economia de energia sustentável ATIVADO.")
        else:
            if not self.modulos["Laboratorio Pesquisa"] and dados["geracao_solar"] > 50:
                self.modulos["Laboratorio Pesquisa"] = True
                acoes.append("[DECISÃO] Energia estabilizada. Laboratório REATIVADO.")

        if dados["temperatura"] > self.limite_temp_max:
            alertas.append(f"[PERIGO] Sobreaquecimento detectado: {dados['temperatura']}°C!")
            acoes.append(
                "[DECISÃO] Acionando resfriamento de emergência. Reduzindo carga de processamento.")

        if dados["sinal_comunicacao"] == 0:
            alertas.append("[FALHA] Perda total de sinal de telemetria com a base na Terra.")
            acoes.append("[DECISÃO] Protocolo autônomo iniciado. Antenas reorientando para o último vetor conhecido.")

        return alertas, acoes

    def renderizar_dashboard(self, dados, alertas, acoes):
        print(Fore.CYAN + "=" * 65)
        print(Fore.CYAN + f"🛰️  PAINEL DE MONITORAMENTO SERS - HORA: {dados['timestamp']}")
        print(Fore.CYAN + "=" * 65)

        print(f"🌡️  Temperatura do Reator: {dados['temperatura']} °C")
        print(f"🔋  Nível da Bateria:      {dados['energia_bateria']} %")
        print(f"☀️  Geração Solar:         {dados['geracao_solar']} kW")
        print(f"📡  Sinal de Conexão:      {dados['sinal_comunicacao']} %")

        print(Fore.CYAN + "-" * 65)
        print("🔧 STATUS DOS MÓDULOS:")
        for modulo, status in self.modulos.items():
            cor_status = Fore.GREEN if status else Fore.RED
            texto_status = "ONLINE" if status else "OFFLINE"
            print(f"  - {modulo}: {cor_status}{texto_status}{Style.RESET_ALL}")

        print(Fore.CYAN + "-" * 65)

        if alertas:
            for alerta in alertas:
                print(Fore.RED + Style.BRIGHT + alerta)

        if acoes:
            for acao in acoes:
                print(Fore.YELLOW + acao)

        if not alertas and not acoes:
            print(Fore.GREEN + Style.BRIGHT + "[OK] Todos os sistemas operando dentro da normalidade.")

        print("\n")

if __name__ == "__main__":
    sistema_sers = MissaoEspacialSERS()
    print(Fore.MAGENTA + Style.BRIGHT + "Iniciando sistema de telemetria da missão espacial...")
    time.sleep(2)

    ciclo = 1
    try:
        while True:
            print(Fore.WHITE + f"--- CAPTURANDO CICLO DE DADOS {ciclo} ---")
            telemetria_atual = sistema_sers.gerar_telemetria()
            alertas_gerados, acoes_tomadas = sistema_sers.processar_ia_basica(telemetria_atual)
            sistema_sers.renderizar_dashboard(telemetria_atual, alertas_gerados, acoes_tomadas)

            ciclo += 1
            time.sleep(3)

    except KeyboardInterrupt:
        print(Fore.RED + "\n[SISTEMA] Monitoramento encerrado pelo operador da missão.")