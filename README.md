# Lead Generation Dashboard for 3D In-Vitro Models

A Streamlit web application that identifies, enriches, and ranks leads from various sources including LinkedIn, PubMed, and conferences.

## Features

- **Stage 1: Identification** - Generate mock leads based on search criteria
- **Stage 2: Enrichment** - Enrich leads with external data (PubMed papers, conference activity)
- **Stage 3: Ranking** - Rank leads by probability score
- **Dashboard** - Searchable table with all lead information
- **Export** - Download leads as CSV

## Deployment on Streamlit Community Cloud

### Prerequisites

1. A GitHub account
2. Your code pushed to a GitHub repository

### Steps

1. **Push your code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy on Streamlit Community Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account
   - Click "New app"
   - Select your repository
   - Set the main file path to `ans.py` (or rename it to `app.py` or `streamlit_app.py`)
   - Click "Deploy"

3. **Your app will be live at**: `https://your-app-name.streamlit.app`

## Local Development

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the App

```bash
streamlit run ans.py
```

## File Structure

```
.
├── ans.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Notes

- This is a demo application using mock data
- For production use, replace mock functions with actual API calls and web scraping
- The app uses mock data generation to simulate lead identification and enrichment

