# NOC Monitoring Stack (Prometheus + Grafana + Alertmanager + Python)

Ambiente completo de monitoramento de infraestrutura e disponibilidade de serviços, projetado para simular rotinas reais de operação em **NOC (Network Operations Center)** utilizando Docker Compose e *Monitoring as Code*.

## Arquitetura

```text
[Host] ────────> Node Exporter (:9100) ────┐
[HTTP / ICMP] ─> Blackbox Exporter (:9115) ┼─> Prometheus (:9090) ──> Grafana (:3000)
                                           │          │
                                           │    (Alert Rules)
                                           │          ▼
                                           └──> Alertmanager (:9093) ──> Python Webhook (:5001)
```

### Componentes
* **Prometheus:** Coleta de métricas (time-series) e avaliação de regras de alerta.
* **Node Exporter:** Métricas de hardware e sistema operacional (CPU, RAM, disco, I/O e rede).
* **Blackbox Exporter:** Monitoramento ativo de disponibilidade externa via **HTTP** e **ICMP (ping)**.
* **Grafana:** Visualização de dashboards com datasource provisionado automaticamente.
* **Alertmanager:** Gerenciamento, agrupamento e roteamento de alertas.
* **NOC Automation (Python):** Serviço HTTP leve que recebe webhooks do Alertmanager e gera logs estruturados de incidentes (`FIRING` / `RESOLVED`), servindo como base para integração com Slack, Discord ou abertura automática de tickets.

## Alertas Configurados
* `TargetDown`: Alvo ou container indisponível por mais de 30s (`critical`).
* `HighCPUUsage`: Uso de CPU acima de 80% por 1 minuto (`warning`).
* `HighMemoryUsage`: Uso de memória RAM acima de 85% por 1 minuto (`warning`).
* `ExternalServiceDown`: Falha em probes HTTP ou ICMP por mais de 30s (`critical`).

## Como Executar

### Pré-requisitos
* Docker e Docker Compose instalados (Linux, Windows com Docker Desktop ou macOS).

### Passo a passo
```bash
git clone [https://github.com/Jainut/noc-monitoring-stack.git](https://github.com/Jainut/noc-monitoring-stack.git)
cd noc-monitoring-stack
docker compose up -d --build
```

### Acessos Locais
* **Grafana:** `http://localhost:3000` (`admin` / `admin`)
* **Prometheus:** `http://localhost:9090`
* **Alertmanager:** `http://localhost:9093`

## Teste de Incidente (Simulação NOC)
Para testar o fluxo completo de alerta até o script Python:

```bash
# Terminal 1: acompanhe o receptor de alertas
docker logs -f noc-automation

# Terminal 2: simule a queda do host monitorado
docker stop noc-node-exporter

# Após ~40s o alerta [FIRING] aparecerá no Terminal 1. Para restaurar:
docker start noc-node-exporter
```

## Dashboards e Alertas

### Métricas do Host (Node Exporter - ID 1860)
![Dashboard Node Exporter](docs/images/node-exporter-dashboard.png)

### Disponibilidade Externa HTTP/ICMP (Blackbox Exporter - ID 7587)
![Dashboard Blackbox Exporter](docs/images/blackbox-dashboard.png)

### Alerta Recebido pelo Script de Automação
![Log Webhook Python](docs/images/webhook-alert-log.png)