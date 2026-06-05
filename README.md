# OpenRouter + Streamlit Project

Questa applicazione Streamlit interroga OpenRouter usando una chiave API letta dal file `.env`.

## 1. Creare un ambiente Python

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Se PowerShell blocca l'esecuzione degli script, esegui una volta:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## 2. Installare le dipendenze

Dopo aver attivato l'ambiente virtuale:

```bash
pip install -r requirements.txt
```

## 3. Configurare il file `.env`

Copia il file di esempio e inserisci la tua chiave OpenRouter:

### macOS / Linux

```bash
cp .env.example .env
```

### Windows PowerShell

```powershell
Copy-Item .env.example .env
```

Apri il file `.env` e modifica i valori:

```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_MODEL=openai/gpt-4o-mini
```

> Nota: il file `.env` è già escluso da Git tramite `.gitignore`.

## 4. Avviare il progetto

```bash
streamlit run app.py
```

Il browser aprirà automaticamente l'app Streamlit.

## 5. Esecuzione con Docker Compose

Assicurati di avere Docker e Docker Compose installati, poi crea il file `.env` come descritto sopra.

Avvia l'applicazione con:

```bash
docker compose up --build
```

L'app sarà disponibile all'indirizzo:

```text
http://localhost:8501
```

Per fermarla:

```bash
docker compose down
```

## 6. Generare l'immagine Docker

Per costruire manualmente l'immagine locale:

```bash
docker build -t your-dockerhub-username/openrouter-streamlit-app:latest .
```

## 7. Pubblicare l'immagine su Docker Hub

Effettua l'accesso a Docker Hub:

```bash
docker login
```

Poi pubblica l'immagine:

```bash
docker push your-dockerhub-username/openrouter-streamlit-app:latest
```

## 8. Struttura del progetto

- `app.py`: applicazione Streamlit
- `Dockerfile`: immagine container basata su python-slim
- `docker-compose.yml`: configurazione per avviare l'app con Docker Compose
- `.env.example`: esempio di configurazione
- `requirements.txt`: dipendenze Python

## 9. Risoluzione problemi rapidi

- Se `streamlit` non è trovato, verifica di aver attivato l'ambiente virtuale e di aver eseguito `pip install -r requirements.txt`.
- Se la chiave API non viene letta, verifica che il file `.env` esista e contenga `OPENROUTER_API_KEY`.
