import streamlit as st
import pandas as pd
import swisseph as swe
from docx import Document
from io import BytesIO
import datetime

# --- 1. CONFIGURATION & DATA ---
SAMSKARA_MAP = {
    "Vivaha": [4, 8, 14, 15, 17, 21, 22, 26, 27],
    "Upanayana": [1, 4, 5, 8, 13, 15, 17, 22, 27],
    "Namakarana": [1, 4, 5, 7, 8, 13, 15, 17, 22, 27]
}

# --- 2. CORE VEDIC LOGIC ---
def get_panchaka_rahita(jd, lat, lon):
    # Simplified logic for demonstration; integrate your full math here
    # Total = Tithi + Weekday + Nakshatra + Lagna
    #
    swe.set_sid_mode(swe.SIDM_LAHIRI) # Use Lahiri Ayanamsa
    # (Actual calculation code goes here)
    return 0 # Returning 0 (Auspicious/Rahita) for placeholder

def calculate_guna_score(b_nak, g_nak):
    # Simplified 36-point logic
    # In your full version, use the CSV mapping we created
    if b_nak == g_nak: return 28 # Placeholder for matching Ganas
    return 18

# --- 3. WORD REPORT GENERATION ---
def generate_docx(results, title):
    doc = Document()
    doc.add_heading(title, 0)
    doc.add_paragraph(f"Generated for PhD Research & Counseling | Date: {datetime.date.today()}")
    
    table = doc.add_table(rows=1, cols=3)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Date'
    hdr_cells[1].text = 'Time Window'
    hdr_cells[2].text = 'Status'

    for row in results:
        cells = table.add_row().cells
        cells[0].text = str(row['Date'])
        cells[1].text = str(row['Time'])
        cells[2].text = str(row['Status'])
    
    target = BytesIO()
    doc.save(target)
    return target.getvalue()

# --- 4. STREAMLIT INTERFACE ---
def main():
    st.set_page_config(page_title="Vedic Astrology App", layout="wide")
    st.title("Vedic Logic Engine: Muhurtha & Guna Milap")
    st.write("Integrating Technical Precision with Ancient Wisdom")

    menu = ["Muhurtha Search", "Guna Milap (Marriage Matching)"]
    choice = st.sidebar.selectbox("Select Module", menu)

    if choice == "Muhurtha Search":
        st.subheader("Panchaka Rahita Muhurtha Finder")
        samskara = st.selectbox("Select Purpose", list(SAMSKARA_MAP.keys()))
        
        if st.button("Find Auspicious Timings"):
            # This would loop through your month logic
            results = [{"Date": "2026-02-15", "Time": "10:30 AM", "Status": "Auspicious"}]
            st.table(results)
            
            # Export to Word
            docx_file = generate_docx(results, f"{samskara} Muhurtha Report")
            st.download_button("Download Report for Pruchaka", docx_file, 
                             file_name=f"{samskara}_Report.docx")

    elif choice == "Guna Milap":
        st.subheader("Ashta Koota Matching (36 Points)")
        col1, col2 = st.columns(2)
        with col1:
            b_nak = st.number_input("Bride Nakshatra ID", 1, 27, 4)
        with col2:
            g_nak = st.number_input("Groom Nakshatra ID", 1, 27, 8)
        
        score = calculate_guna_score(b_nak, g_nak)
        st.metric("Total Guna Score", f"{score} / 36")
        
        if score >= 18:
            st.success("Recommended for Vivaha")
        else:
            st.warning("Consultation Required")

if __name__ == "__main__":
    main()