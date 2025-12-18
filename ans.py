import streamlit as st
import pandas as pd
import random  # For mock data generation

# Mock data generator for leads (simulates crawling LinkedIn, PubMed, etc.)
def generate_mock_leads(num_leads=500):
    leads = []
    titles = ["Director of Toxicology", "Head of Preclinical Safety", "VP of Hepatic Research", "Senior Scientist", "Junior Researcher"]
    companies = ["BioTech Innovate", "PharmaCorp", "Oncology Labs", "StartupBio", "UnivResearch"]
    locations_person = ["Remote in Colorado", "Basel, Switzerland", "Boston, MA", "Bay Area, CA", "Texas"]
    locations_hq = ["Cambridge, MA", "Basel, Switzerland", "Boston, MA", "Bay Area, CA", "Boulder, CO"]
    domains = ["biotechinnovate.com", "pharmacorp.ch", "oncologylabs.com", "startupbio.com", "univresearch.edu"]
    
    for i in range(num_leads):
        name = f"Lead {i+1}"
        title = random.choice(titles)
        company = random.choice(companies)
        location_person = random.choice(locations_person)
        location_hq = random.choice(locations_hq)
        email = f"{name.lower().replace(' ', '.')}@{random.choice(domains)}"
        linkedin = f"linkedin.com/in/{name.lower().replace(' ', '')}"
        
        # Mock enrichment: Simulate querying external DBs
        phone = f"+1-{random.randint(100,999)}-{random.randint(100,999)}-{random.randint(1000,9999)}"  # Mock phone
        
        # Mock signals for ranking
        role_fit = 30 if "Toxicology" in title or "Safety" in title else 0
        company_intent = 20 if random.random() > 0.5 else 0  # Simulate funding
        technographic = 15 if random.random() > 0.7 else 0  # Simulate tech use
        location = 10 if "Boston" in location_hq or "Bay Area" in location_hq else 0
        scientific_intent = 40 if random.random() > 0.6 else 0  # Simulate recent paper
        
        score = role_fit + company_intent + technographic + location + scientific_intent
        
        leads.append({
            "Name": name,
            "Title": title,
            "Company": company,
            "Location (Person/HQ)": f"{location_person} / {location_hq}",
            "Email": email,
            "Phone": phone,  # Added for enrichment
            "LinkedIn": linkedin,
            "Probability Score": score
        })
    
    return leads

# Simulate PubMed search (real: use NCBI API)
def mock_pubmed_search(keyword="Drug-Induced Liver Injury"):
    # In real: requests.get(f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={keyword}&retmax=10")
    # Here, mock recent papers
    return ["Paper on Liver Toxicity 2023", "3D Models in Toxicology 2022"] if random.random() > 0.5 else []

# Simulate conference scraping (e.g., SOT site)
def mock_conference_scrape(site="https://www.toxicology.org/"):
    # In real: Use requests + BeautifulSoup to scrape attendee lists
    # Mock: Simulate finding presenters (no actual HTTP request to avoid deployment issues)
    presenters = ["Dr. Emily Carter", "Prof. John Liu"] if random.random() > 0.5 else []
    return presenters

# Main app
def main():
    st.title("Lead Generation Dashboard for 3D In-Vitro Models")
    st.markdown("Demo web agent: Identifies, enriches, and ranks leads from LinkedIn, PubMed, Conferences, etc.")
    
    # Stage 1: Identification (Mock LinkedIn search)
    st.header("Stage 1: Identification")
    criteria = st.text_input("Enter search criteria (e.g., Director of Toxicology)", "Director of Toxicology")
    num_leads = st.slider("Number of leads to generate", 5, 500, 50)
    
    if st.button("Run Web Agent"):
        # Simulate crawling
        leads = generate_mock_leads(num_leads)
        
        # Stage 2: Enrichment (Mock external queries)
        st.header("Stage 2: Enrichment")
        with st.spinner("Enriching leads with external data..."):
            for lead in leads:  # Enrich all leads
                # Mock PubMed check
                papers = mock_pubmed_search()
                if papers:
                    lead["Recent Papers"] = ", ".join(papers)
                else:
                    lead["Recent Papers"] = "None"
                
                # Mock conference check
                attendees = mock_conference_scrape()
                if lead["Name"] in attendees:
                    lead["Conference Activity"] = "Attended SOT 2023"
                else:
                    lead["Conference Activity"] = "None"
        
        # Stage 3: Ranking (Already calculated in mock data)
        st.header("Stage 3: Ranking")
        df = pd.DataFrame(leads)
        df = df.sort_values(by="Probability Score", ascending=False).reset_index(drop=True)
        df["Rank"] = df.index + 1
        
        # Output: Searchable table
        st.header("Lead Generation Dashboard")
        search_term = st.text_input("Search (e.g., Boston or Oncology)", "")
        if search_term:
            df = df[df.apply(lambda row: search_term.lower() in str(row).lower(), axis=1)]
        
        st.dataframe(df[["Rank", "Probability Score", "Name", "Title", "Company", "Location (Person/HQ)", "Email", "LinkedIn", "Recent Papers", "Conference Activity"]])
        
        # Export to CSV
        csv = df.to_csv(index=False)
        st.download_button("Download as CSV", csv, "leads.csv", "text/csv")

if __name__ == "__main__":
    main()
