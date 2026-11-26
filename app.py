import streamlit as st
import sqlite3
from thefuzz import fuzz

st.set_page_config(page_title="Electoral Roll Search System", page_icon="🗳️", layout="wide")

st.title("🗳️ Electoral Roll Search System")
st.caption("Search across Ward, Gram Panchayat Serial No, Telugu Name, English Phonetic Spelling, or EPIC.")

conn = sqlite3.connect("voters.db")
cursor = conn.cursor()
cursor.execute("SELECT DISTINCT ward_name FROM voters WHERE ward_name IS NOT NULL")
wards = [row[0] for row in cursor.fetchall()]
conn.close()

col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    search_query = st.text_input("Enter Voter Name, EPIC, or GP Serial No:", placeholder="e.g. సునీత or sunita or TAV1735884 or 25")
with col2:
    selected_ward = st.selectbox("Filter by Ward", ["All"] + wards)
with col3:
    match_sensitivity = st.slider("Match Sensitivity (Fuzzy %)", min_value=50, max_value=90, value=65)

if search_query:
    conn = sqlite3.connect("voters.db")
    cursor = conn.cursor()

    query_sql = """
        SELECT id, ward_name, gp_serial_no, epic_number, name_telugu, name_en, 
               relation_type, relation_name, house_number, age, gender, page_number
        FROM voters
    """
    if selected_ward != "All":
        query_sql += f" WHERE ward_name = '{selected_ward}'"

    cursor.execute(query_sql)
    all_records = cursor.fetchall()
    conn.close()

    q = search_query.strip().lower()
    exact_matches = []
    fuzzy_matches = []

    for r in all_records:
        rec_id, ward, gp_no, epic, name_te, name_en, rel_type, rel_name, house_no, age, gender, page_no = r
        
        if (epic and q in epic.lower()) or (str(gp_no) == q) or (name_te and q in name_te.lower()) or (name_en and q in name_en.lower()):
            exact_matches.append((r, 100))
            continue

        score_te = fuzz.partial_ratio(q, name_te.lower()) if name_te else 0
        score_en = fuzz.partial_ratio(q, name_en.lower()) if name_en else 0
        best_score = max(score_te, score_en)

        if best_score >= match_sensitivity:
            fuzzy_matches.append((r, best_score))

    fuzzy_matches.sort(key=lambda x: x[1], reverse=True)
    total_found = len(exact_matches) + len(fuzzy_matches)

    if total_found > 0:
        st.success(f"Found {total_found} result(s) ({len(exact_matches)} direct, {len(fuzzy_matches)} possible/fuzzy matches)")

        def display_card(r, score=None):
            rec_id, ward, gp_no, epic, name_te, name_en, rel_type, rel_name, house_no, age, gender, page_no = r
            badge = f'<span style="background-color:#2563eb;color:white;padding:3px 8px;border-radius:5px;font-size:12px;">{ward}</span>'
            gp_badge = f'<span style="background-color:#059669;color:white;padding:3px 8px;border-radius:5px;font-size:12px;margin-left:5px;">గా.పం. వరుస సంఖ్య: {gp_no if gp_no else "N/A"}</span>'
            match_badge = f'<span style="background-color:#eab308;color:black;padding:3px 8px;border-radius:5px;font-size:12px;margin-left:5px;">Match: {score}%</span>' if score and score < 100 else ""

            st.markdown(f"""
            <div style="border: 1px solid #e2e8f0; border-radius: 8px; padding: 16px; margin-bottom: 12px; background-color: #ffffff; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <h3 style="margin:0; color:#1e293b;">{name_te or 'పేరు అందుబాటులో లేదు'} <span style="font-size: 15px; color: #64748b; font-weight:normal;">({name_en or 'N/A'})</span></h3>
                    <div>{badge} {gp_badge} {match_badge}</div>
                </div>
                <hr style="margin: 10px 0; border: none; border-top: 1px solid #f1f5f9;" />
                <p style="margin: 4px 0;"><b>EPIC (ఓటరు ID):</b> <code>{epic}</code> &nbsp;|&nbsp; <b>ఇంటి నం:</b> {house_no or 'N/A'} &nbsp;|&nbsp; <b>వయస్సు:</b> {age or 'N/A'} &nbsp;|&nbsp; <b>లింగం:</b> {gender or 'N/A'}</p>
                <p style="margin: 4px 0;"><b>{rel_type} పేరు:</b> {rel_name or 'N/A'} &nbsp;|&nbsp; <b>PDF పేజీ:</b> Page {page_no}</p>
            </div>
            """, unsafe_allow_html=True)

        if exact_matches:
            st.subheader("🎯 Direct Matches")
            for r, s in exact_matches:
                display_card(r, s)

        if fuzzy_matches:
            st.subheader("🔍 Possible / Close Matches (Fuzzy)")
            for r, s in fuzzy_matches:
                display_card(r, s)
    else:
        st.warning("No records found matching query.")
