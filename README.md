# Linux API

API em Python (Flask) para monitoramento de métricas do sistema Linux.

---

## Funcionalidades

- Endpoint `/status` → verifica se a API está ativa  
- Endpoint `/system` → retorna uso de CPU, memória e disco  

---

## Tecnologias

- Python
- Flask
- Linux

---

## Como executar

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```

---

## Endpoints

### GET /status

```json
{
  "status": "ok"
}
```

---

### GET /system

```json
{
  "cpu_usage_percent": 64.3,
  "memory_usage_percent": 41.34,
  "disk_usage_percent": 46
}
```

---

## Estrutura

```
linux-api/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   └── system_info.py
├── run.py
```

---

## Objetivo

Projeto desenvolvido para prática de backend com Python integrado a comandos do sistema Linux.
