# Interactive Threat Intelligence Dashboard
A Python-based cybersecurity tool that parses server authentication logs to visualize brute-force attack vectors in real-time.

# Project Overview:
The project bridges the gap between raw security data and intuitive UI design. It uses Regular Expressions (Regex) to scan `auth.log` files for failed SSH login attempts, aggregates the data by IP address, and renders a dark-mode interactive dashboard.

# Features:
* **Automated Log Parsing**: Extracts IPv4 addresses from complex server logs.
* **Data Visualization**: Interactive bar charts showing the frequency of failed attempts.
* **Modern UI**: Clean, accessible design built with Plotly and Dash.

# Technical Stack:
* **Language**: Python
* **Backend**: Pandas (Data Manipulation), Regex (Pattern Matching)
* **Frontend**: Dash / Plotly (Web Framework)

# How to Run:
1. Clone the repository.
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `.\venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run the app: `python app.py`