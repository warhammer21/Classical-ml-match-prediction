## Local Development Setup

### Prerequisites
- Python 3.10+ (project uses Python 3.14 via uv)
- uv (for Python version and package management)
- Real match data CSV saved locally (see Data Setup below)

### Data Setup
Download the match data CSV and save it locally:
```
/Users/<your-username>/Downloads/spi_matches.csv
```

Update `backend/fakecsvprovider/__main__.py` to point to your local file:
```python
@app.route('/fixture.csv')
def fixture() -> str:
    with open('/Users/<your-username>/Downloads/spi_matches.csv', 'r') as f:
        return f.read()
```

### Python Setup
if already exit 
just do .......
cd backend
source .venv/bin/activate
```bash
cd backend
uv venv --python 3.14
source .venv/bin/activate
uv pip install -r requirements.txt
```

### Environment Variables
Create a `.env` file in the `backend` directory:
```bash
cat > backend/.env << 'EOF'
export CSV_LOCATION=http://localhost:5002/fixture.csv
export FOOTBALL_DATA_API_KEY=fake-key-for-testing
EOF
```

### Running the App

**IMPORTANT: Always start servers in this order!**

**Terminal 1 — Start fakecsvprovider FIRST:**
```bash
cd backend
source .venv/bin/activate
python3 -m fakecsvprovider
```

Wait until you see:
```
Running on http://0.0.0.0:5002
```

**Terminal 2 — THEN start matchpredictor:**
```bash
cd backend
source .venv/bin/activate
source .env
python3 -m matchpredictor
```

Wait until you see:
```
Running on http://127.0.0.1:5001
```

### Running the Report
Make sure both servers are running, then:
```bash
cd backend
source .venv/bin/activate
source .env
python3 report.py
```

### Testing the API
```bash
# Get available models
curl http://localhost:5001/models

# Get available teams
curl http://localhost:5001/teams

# Get a prediction
curl "http://localhost:5001/forecast?home_name=Chelsea&away_name=Burnley&league=Barclays+Premier+League&model_name=Points"
```

### Notes
- fakecsvprovider must be running before matchpredictor starts
- matchpredictor trains ALL models on startup — this takes a few seconds
- report.py requires both servers running
- requirements.txt uses `>=` not `==` for compatibility with Python 3.12+

undertading the training ina dummy script 
