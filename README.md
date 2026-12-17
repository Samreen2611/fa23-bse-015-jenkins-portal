# Assignment Submission Portal (CSC418 Lab Midterm)

Flask portal jahan students name, registration number, assignment title aur submission URL submit karte hain.
Har push par GitHub Actions tests chalata hai aur report local machine par `test-report.json` me save hoti hai.

## Setup
```
pip install -r requirements.txt
```

## Run the application
```
python app.py
```
Open http://localhost:5000

## Run the tests
```
python -m pytest
```

## Start the receiver
```
python receiver.py
```
Receiver `http://localhost:8000/report` par sunta hai aur report `test-report.json` me likhta hai.
Demo ke dauran isko chalta rakho.

## CI pipeline
`.github/workflows/ci.yml` har push par chalti hai (self-hosted runner, laptop par):
1. dependencies install
2. pytest run (junit.xml banta hai; fail hua to step fail)
3. `ci/send_report.py` junit.xml ko JSON report me badal ke receiver ko POST karta hai (pass/fail dono me)

### Runner setup
GitHub repo -> Settings -> Actions -> Runners -> New self-hosted runner, wahan di gayi commands apne laptop par chalao,
phir `./run.sh` (Linux/Mac) ya `run.cmd` (Windows) se runner start rakho.

### Alternative: GitHub-hosted runner + tunnel
`runs-on: ubuntu-latest` karo, `ngrok http 8000` chalao aur ngrok URL ko `RECEIVER_URL` me daalo (repo secret).
