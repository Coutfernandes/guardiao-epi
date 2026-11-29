# Guardiao EPI

<div align="center">

![Guardiao EPI](https://img.shields.io/badge/Guardiao-EPI-003050?style=for-the-badge&logo=shield&logoColor=white)

**Sistema inteligente de monitoramento de EPIs com Visao Computacional em tempo real**

[![MIT License](https://img.shields.io/badge/License-MIT-22C55E?style=flat-square)](https://choosealicense.com/licenses/mit/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-6.0.3-092E20?style=flat-square&logo=django&logoColor=white)](https://djangoproject.com)
[![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=black)](https://reactjs.org)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-detec%C3%A7%C3%A3o%20de%20EPIs-FF6B35?style=flat-square)](https://ultralytics.com)

[🐛 Reportar Bug](https://github.com/Coutfernandes/guardiao-epi/issues) · [💡 Solicitar Feature](https://github.com/Coutfernandes/guardiao-epi/issues)

</div>

---

## 📋 Sobre o Projeto

O **Guardiao EPI** e um sistema de monitoramento de seguranca do trabalho que utiliza **Inteligencia Artificial** para detectar o uso de Equipamentos de Protecao Individual (EPIs).

O sistema roda localmente: o Django captura o video da webcam do notebook (ou, opcionalmente, de uma camera IP via RTSP), analisa os quadros com um modelo **YOLOv8** de 10 classes (presenca e ausencia de luvas, oculos, capacete, botina e colete), grava ocorrencias e alertas em um banco SQLite e gera relatorios em PDF.

> 💡 Projeto desenvolvido como **Trabalho de Conclusao de Curso (TCC) — 2026**

---

## ✨ Principais Funcionalidades

- 🎯 **Deteccao em Tempo Real** — YOLOv8 detecta EPIs (ver metricas do modelo abaixo)
- 📷 **Stream ao Vivo** — visualize o video com bounding boxes diretamente no dashboard
- 🚨 **Alertas Automaticos** — O Dashboard atualiza alertas e ocorrencias a cada 5 segundos
- 📊 **Dashboard Interativo** — indicadores de conformidade e status das cameras, atualizado a cada 5 segundos
- 📄 **Relatorios em PDF** — exportacao de dados de ocorrencias com um clique
- ⚙️ **Configuracao por Camera** — defina quais EPIs sao obrigatorios por camera. A tela de EPIs obrigatorios por camera salva as escolhas, mas elas ainda nao filtram o que e gravado no stream e no agente
- 🔒 **Autenticacao JWT** — login obrigatorio para acessar a API, exceto /api/deteccao/receber/, usado pelo agente. O perfil (administrador ou supervisor) e gravado no cadastro e devolvido no login; a restricao de acoes por perfil ainda nao esta implementada.
- 📝 **Log de Auditoria** — rastreamento completo de acoes dos usuarios
- 💻 **Execução 100% local** — Django, React e SQLite, com a webcam do notebook ou uma câmera IP

---

## 🌐 URLs do Sistema

| Servico | URL |
|---------|-----|
| 🖥️ Frontend (Dashboard) | http://localhost:5173 |
| 🔌 Backend (API REST) | http://localhost:8000/api |
| ⚙️ Admin Django | http://localhost:8000/admin/ |

---

## 🛠️ Tecnologias Utilizadas

### Backend
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0.3-092E20?style=flat-square&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST-3.17-FF1709?style=flat-square)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=flat-square&logo=sqlite&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-Auth-000000?style=flat-square&logo=jsonwebtokens)

### Frontend
![React](https://img.shields.io/badge/React-19-61DAFB?style=flat-square&logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-8.0-646CFF?style=flat-square&logo=vite&logoColor=white)
![Axios](https://img.shields.io/badge/Axios-Latest-5A29E4?style=flat-square)
![Lucide](https://img.shields.io/badge/Lucide_React-1.12.0-F56565?style=flat-square)

### Inteligencia Artificial
![YOLOv8](https://img.shields.io/badge/YOLOv8n-Ultralytics-FF6B35?style=flat-square)
![OpenCV](https://img.shields.io/badge/OpenCV-4.13-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-2.x-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)

---

## 🏗️ Arquitetura do Sistema

```
Webcam do notebook (indice 0) ou camera IP (RTSP)
        ↓
Django (localhost:8000)
  ├── Stream MJPEG: /api/cameras/ID/stream/
  ├── YOLOv8: deteccao de EPIs e pessoas
  ├── monitor.py: grava ocorrencias e alertas (cooldown de 30 segundos)
  └── SQLite (db.sqlite3)
        ↓ API REST + JWT
React 19 + Vite (localhost:5173)
  └── Dashboard, Cameras, Alertas, Relatorios
```

> Pelo stream do Django, as ocorrencias so sao gravadas enquanto ele esta aberto no **Dashboard** ou em **Cameras**. Cooldown: 30 segundos para `epi_ausente` e `conformidade`, e 24 horas para `equipment_fault`.

---

## 🤖 Modelo de IA

| Atributo | Valor |
|----------|-------|
| Modelo base | YOLOv8n (nano) |
| Dataset | PPEKit — [Roboflow](https://universe.roboflow.com/tprashant1729/ppekit) |
| Total de imagens | 1079 |

| Métrica | Modelo apresentado (TCC) | Modelo atual (retreinado) |
|---------|--------------------------|---------------------------|
| **mAP50** | **83,8%** | **74,5%** |
| Precisão | 89,0% | 84,4% |
| Recall | 76,7% | 66,6% |
| Épocas | 30 | 30 |

> **Nota:** o modelo atual foi retreinado no Google Colab (YOLOv8n, 30 épocas, imgsz=640, dataset PPEKit versão 1 com 1.079 imagens e 10 classes). A classe `no shoes` teve apenas 1 exemplo na validação, e a métrica dela não é confiável.

As métricas foram medidas com imagens de 640 pixels, e o stream do Django roda a inferência em 320.

### Classes Detectadas

| ID | Classe | Traducao |
|----|--------|----------|
| 0 | gloves | Luvas presentes ✅ |
| 1 | goggles | Oculos presentes ✅ |
| 2 | helmet | Capacete presente ✅ |
| 3 | no gloves | Sem luvas ❌ |
| 4 | no goggles | Sem oculos ❌ |
| 5 | no helmet | Sem capacete ❌ |
| 6 | no shoes | Sem botina ❌ |
| 7 | no vest | Sem colete ❌ |
| 8 | shoes | Botina presente ✅ |
| 9 | vest | Colete presente ✅ |

---

## 🚀 Comecando

### 📦 Pre-requisitos

- [Python 3.12+](https://python.org/downloads/)
- [Node.js 22+](https://nodejs.org/)
- [Git](https://git-scm.com/)

### 💻 Instalacao

**1. Clone o repositorio**

```bash
git clone https://github.com/Coutfernandes/guardiao-epi.git
cd guardiao-epi
```

**2. Configure o ambiente virtual**

```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

**3. Instale as dependencias do backend**

```bash
pip install -r requirements.txt
```

**4. Configure as variaveis de ambiente**

Crie um arquivo `.env` na raiz do projeto com:

```env
DEBUG=True
SECRET_KEY=<chave com 32 ou mais caracteres>
DATABASE_URL=sqlite:///db.sqlite3
```

**5. Crie a pasta de modelos**

```bash
mkdir models
```

Coloque em `models\` os arquivos `epi_detector.pt` e `yolov8n.pt`. Os dois sao ignorados pelo Git; o `yolov8n.pt` e baixado pela biblioteca `ultralytics` se nao existir.

**6. Execute as migracoes e inicie o servidor**

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**7. Configure o frontend**

Na raiz do projeto, crie o arquivo `frontend/.env`:

```powershell
Set-Content -Path frontend\.env -Value "VITE_API_URL=http://localhost:8000/api"
```

Sem esse arquivo, o video nao aparece. Se o `npm run dev` ja estiver rodando, reinicie-o depois de criar o arquivo.

**8. Instale e inicie o frontend**

```bash
cd frontend
npm install
npm run dev
```

**9. Acesse no navegador**

```
http://localhost:5173
```

### Stream ao vivo

Cadastre a camera em **Cameras > Adicionar** com **URL Stream** `0` (webcam do notebook) ou com a URL RTSP da camera IP.

A camera nova comeca **offline**. Clique no icone de Wi-Fi (**verificar**): com a camera online, o video aparece.

### 🐳 Deploy com Docker

`Dockerfile` e `docker-compose.yml` foram usados no deploy original (VPS + PostgreSQL). Eles continuam no repositorio e **nao** sao usados na versao local.

---

## 🤖 Agente Local

O agente e um script independente que roda no notebook com acesso a camera:

### Instalacao do Agente

O arquivo `agente_guardiao.py` ja esta na raiz do projeto clonado, e o `requirements.txt` cobre as dependencias.

### Execucao do Agente (opcional)

> ⚠️ O agente ainda **nao** aceita webcam: o `--rtsp` e lido como texto, e o OpenCV nao abre a webcam com `"0"`. A webcam funciona pelo stream do Django.

```bash
python agente_guardiao.py --rtsp "rtsp://USUARIO:SENHA@192.168.0.14:554/cam/realmonitor?channel=1&subtype=1" --django "http://localhost:8000/api/deteccao/receber/" --camera-id 1
```

---

## 🗂️ Estrutura de Pastas

```
📦 guardiao-epi
├── 📁 apps/
│   ├── 📁 authentication/    # JWT, Usuarios, Log de Auditoria
│   ├── 📁 cameras/           # Cameras, Stream MJPEG, Config EPI
│   └── 📁 deteccao/          # Ocorrencias, Alertas, Pipeline YOLOv8
│       ├── 📄 monitor.py     # Registro a partir do stream
│       └── 📄 scheduler.py   # Agendador (desativado)
├── 📁 config/                # settings.py, urls.py
├── 📁 frontend/
│   └── 📁 src/
│       ├── 📁 components/    # Layout.jsx
│       ├── 📁 context/       # AuthContext (JWT)
│       ├── 📁 pages/         # Dashboard, Cameras, Alertas, Relatorios, Login, ConfiguracaoEPIs
│       └── 📁 services/      # api.js (Axios)
├── 📁 media/                 # Imagens das ocorrencias
├── 📁 models/                # epi_detector.pt e yolov8n.pt (ignorados pelo Git)
├── 📄 agente_guardiao.py     # Agente de borda local (captura, IA e stream, com uma thread por envio)
├── 📄 Dockerfile             # opcional, nao usado localmente
├── 📄 docker-compose.yml     # opcional, nao usado localmente
└── 📄 requirements.txt       # Completo (com YOLOv8)
```

---

## 🔌 API REST

| Metodo | Endpoint | Descricao |
|--------|----------|-----------|
| POST | `/api/auth/login/` | Login — retorna tokens JWT |
| POST | `/api/auth/logout/` | O logout limpa a sessao no navegador. A invalidacao do refresh token no servidor exige o app token_blacklist do SimpleJWT, que nao esta instalado. |
| POST | `/api/auth/token/refresh/` | Renovar o access token a partir do refresh token |
| GET | `/api/cameras/` | Listar cameras |
| POST | `/api/cameras/{id}/verificar/` | Verificar status RTSP |
| GET | `/api/cameras/{id}/stream/` | Stream MJPEG ao vivo |
| GET | `/api/deteccao/ocorrencias/` | Listar ocorrencias |
| GET | `/api/deteccao/alertas/` | Listar alertas |
| PATCH | `/api/deteccao/alertas/{id}/reconhecer/` | Reconhecer alerta |
| POST | `/api/deteccao/receber/` | Receber dados do agente (publico) |
| GET | `/api/deteccao/relatorio/pdf/` | Gerar relatorio PDF |

> O endpoint `stream/` exige `?token=` (access token JWT) e devolve 503 se a camera estiver offline.

---

## 👥 Equipe

| Nome | Matricula | Funcao |
|------|-----------|--------|
| Matheus Fernandes Coutinho | 2408725 | Desenvolvedor Fullstack |
| Daniel Barbosa Figueiredo | 2422527 | Redes e Camera IP |
| Adailton Gustavo Paixao dos Santos | 2403879 | Documentacao |
| Levi Gustavo Coelho Maciel | 2408845 | Documentacao |
| Alex Gonhi Ribeiro Junior | 2394569 | Documentacao |

---

## 📄 Licenca

Este projeto esta sob a licenca MIT. Veja o arquivo [LICENSE](LICENSE.) para mais detalhes.

---

## 👨‍💻 Autor

**Matheus Fernandes Coutinho**

- GitHub: [@Coutfernandes](https://github.com/Coutfernandes)

---

##  Agradecimentos

- Dataset [PPEKit](https://universe.roboflow.com/tprashant1729/ppekit) disponibilizado no Roboflow Universe
- [Ultralytics YOLOv8](https://ultralytics.com) pelo framework de deteccao de objetos
- Icones por [Lucide Icons](https://lucide.dev)

---

<div align="center">

⭐ Se este projeto foi util, considere dar uma estrela!


</div>
