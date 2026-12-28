# Tech Ops Hub (3 Separate Consoles & 3 Separate Databases)

Each lane has its own dedicated page AND its own SQLite database file:
- **Dataset Health Console (AI / Data Science)** -> `pages/1_Dataset_Health_Console.py` -> `datasets/ai_models.db`
- **Incident Console (Cyber Security)** -> `pages/2_Incident_Console.py` -> `datasets/cyber_incidents.db`
- **Ops Console (IT)** -> `pages/3_Ops_Console.py` -> `datasets/it_ops.db`
- **Shared Auth Database** -> `datasets/users.db`

## Setup & Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
echo "GROQ_API_KEY=your_key_here" > .env
streamlit run Home.py
```
