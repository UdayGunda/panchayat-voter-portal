import streamlit as st
import sqlite3

st.set_page_config(
    page_title="State Election Commission • Electoral Roll Verification Portal",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Telugu:wght@600;700;800&family=Plus+Jakarta+Sans:wght@600;700;800;900&display=swap');

    /* Strip Streamlit Default Chrome */
    header[data-testid="stHeader"], #MainMenu, footer, .stDeployButton {
        display: none !important;
        visibility: hidden !important;
        height: 0 !important;
    }

    .stApp {
        background-color: #F0F2F5 !important;
        color: #111827 !important;
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    .block-container {
        max-width: 620px !important;
        width: 100% !important;
        margin: 0 auto !important;
        padding-top: 0.8rem !important;
        padding-bottom: 4rem !important;
        padding-left: 12px !important;
        padding-right: 12px !important;
    }

    /* Statutory Masthead: Balanced Proportions */
    .gov-masthead {
        background: #FFFFFF;
        border-top: 3.5px solid #138808;
        border-bottom: 2px solid #002B49;
        border-radius: 8px;
        padding: 10px 14px;
        margin-bottom: 14px;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 10px;
    }
    .gov-title-block {
        display: flex;
        align-items: center;
        gap: 8px;
        min-width: 0;
        flex: 1;
    }
    .gov-emblem {
        font-size: 24px;
        line-height: 1;
        flex-shrink: 0;
    }
    .gov-text-group {
        display: flex;
        flex-direction: column;
        min-width: 0;
    }
    .gov-portal-name {
        font-size: 13.5px;
        font-weight: 800;
        color: #002B49;
        letter-spacing: -0.2px;
        text-transform: uppercase;
        line-height: 1.2;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    .gov-sub-dept {
        font-size: 10px;
        font-weight: 600;
        color: #64748B;
        letter-spacing: 0.2px;
        line-height: 1.2;
        margin-top: 2px;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    /* Balanced Attribution Badge */
    .gov-desk-badge {
        background: #FFFDF5;
        border: 1px solid #D97706;
        border-radius: 6px;
        padding: 5px 10px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
        box-shadow: 0 1px 3px rgba(217, 119, 6, 0.12);
        flex-shrink: 0;
    }
    .badge-telugu-lead {
        font-family: 'Noto Sans Telugu', sans-serif;
        font-size: 10.5px;
        font-weight: 800;
        color: #92400E;
        line-height: 1.15;
        letter-spacing: 0.1px;
    }
    .badge-english-title {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 10px;
        font-weight: 800;
        color: #78350F;
        text-transform: uppercase;
        letter-spacing: 0.4px;
        line-height: 1.15;
        margin-top: 2px;
    }

    /* Form Controls */
    .stTextInput > div > div > input {
        background: #FFFFFF !important;
        color: #0F172A !important;
        border: 1.5px solid #CBD5E1 !important;
        border-radius: 6px !important;
        font-size: 14.5px !important;
        font-weight: 600 !important;
        padding: 9px 12px !important;
        min-height: 44px !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #002B49 !important;
        box-shadow: 0 0 0 3px rgba(0, 43, 73, 0.12) !important;
    }
    .stSelectbox > div > div {
        background: #FFFFFF !important;
        color: #0F172A !important;
        border: 1.5px solid #CBD5E1 !important;
        border-radius: 6px !important;
        font-weight: 700 !important;
        min-height: 44px !important;
    }

    /* Record Slip Card */
    .gov-elector-card {
        background: #FFFFFF;
        border: 1.5px solid #CBD5E1;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        margin-top: 12px;
        margin-bottom: 14px;
        overflow: hidden;
    }
    .card-top {
        background: #F8FAFC;
        padding: 7px 14px;
        border-bottom: 1px solid #E2E8F0;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .ward-statutory-tag {
        font-size: 10.5px;
        font-weight: 800;
        color: #002B49;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .status-active-pill {
        font-size: 10px;
        font-weight: 800;
        color: #166534;
        background: #DCFCE7;
        border: 1px solid #BBF7D0;
        padding: 2px 7px;
        border-radius: 4px;
        text-transform: uppercase;
        letter-spacing: 0.4px;
    }

    .card-body {
        padding: 14px 16px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
    }
    .elector-name {
        font-size: 19px;
        font-weight: 800;
        color: #0F172A;
        letter-spacing: -0.3px;
        text-transform: uppercase;
        line-height: 1.2;
    }
    .relation-row {
        font-size: 12.5px;
        font-weight: 500;
        color: #475569;
        margin-top: 3px;
    }
    .relation-row strong {
        color: #0F172A;
        font-weight: 700;
        text-transform: uppercase;
    }

    .serial-ingot {
        background: linear-gradient(180deg, #F59E0B 0%, #D97706 100%);
        color: #FFFFFF;
        border-radius: 7px;
        padding: 8px 12px;
        text-align: center;
        min-width: 88px;
        border: 1px solid #B45309;
        box-shadow: 0 2px 5px rgba(217, 119, 6, 0.22);
        display: flex;
        flex-direction: column;
        align-items: center;
    }
    .serial-caption {
        font-size: 8.5px;
        font-weight: 800;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        display: block;
        line-height: 1;
        opacity: 0.95;
    }
    .serial-number {
        font-family: -apple-system, BlinkMacSystemFont, monospace;
        font-size: 26px;
        font-weight: 900;
        line-height: 1.1;
        margin-top: 2px;
    }

    .gov-perforation {
        background: #F1F5F9;
        border-top: 1.5px dashed #94A3B8;
        border-bottom: 1.5px dashed #94A3B8;
        padding: 7px 14px;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    .perforation-title {
        font-size: 10.5px;
        font-weight: 800;
        color: #334155;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .counterfoil-label {
        font-size: 9.5px;
        font-weight: 800;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }

    .adjacent-table {
        background: #FAFAFA;
        padding: 6px 14px;
    }
    .adjacent-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 5px 0;
        font-size: 12px;
    }
    .adjacent-row:not(:last-child) {
        border-bottom: 1px solid #E2E8F0;
    }
    .adj-sl {
        font-family: monospace;
        font-weight: 800;
        color: #002B49;
        margin-right: 6px;
    }
    .adj-name {
        font-weight: 600;
        color: #1E293B;
        text-transform: uppercase;
    }
    .adj-meta {
        font-size: 10.5px;
        color: #64748B;
        text-transform: uppercase;
        font-weight: 600;
    }
    .adj-boundary {
        font-size: 10.5px;
        color: #94A3B8;
        font-style: italic;
        padding: 3px 0;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def get_db():
    return sqlite3.connect("voters_clean.db", check_same_thread=False)

conn = get_db()

# Statutory Masthead: Fixed Proportions
st.markdown("""<div class="gov-masthead">
<div class="gov-title-block">
<span class="gov-emblem">🇮🇳</span>
<div class="gov-text-group">
<div class="gov-portal-name">Electoral Roll Verification Portal</div>
<div class="gov-sub-dept">State Election Authority • Gram Panchayat Electoral Roll</div>
</div>
</div>
<div class="gov-desk-badge">
<span class="badge-telugu-lead">ప్రజా సేవా సారథ్యం</span>
<span class="badge-english-title">TULASI KORUPOLU YOUTH WING</span>
</div>
</div>""", unsafe_allow_html=True)

# Portal Query Controls
col1, col2 = st.columns([1, 2.3])

with col1:
    ward_filter = st.selectbox(
        "WARD / SECTION",
        ["All Wards", "ward 1", "ward 2", "ward 3", "ward 4", "ward 5", "ward 6", "ward 7", "ward 8"]
    )

with col2:
    search_query = st.text_input(
        "ELECTOR SEARCH (శోధన)",
        placeholder="Enter Elector Name, Relation, or Sl. No..."
    )

if search_query.strip():
    raw_q = search_query.strip().lower()
    cur = conn.cursor()
    
    if raw_q.isdigit():
        cur.execute("""
            SELECT serial_no, ward_no, voter_name, relation_name 
            FROM voters 
            WHERE serial_no = ?
        """, (int(raw_q),))
    else:
        tokens = [f"%{t}%" for t in raw_q.split()]
        where_clauses = ["(voter_name LIKE ? OR relation_name LIKE ?)" for _ in tokens]
        params = []
        for t in tokens:
            params.extend([t, t])
            
        combined_where = " AND ".join(where_clauses)
        
        if ward_filter == "All Wards":
            sql = f"""
                SELECT serial_no, ward_no, voter_name, relation_name 
                FROM voters 
                WHERE {combined_where}
                ORDER BY serial_no ASC
                LIMIT 15
            """
        else:
            sql = f"""
                SELECT serial_no, ward_no, voter_name, relation_name 
                FROM voters 
                WHERE ward_no = ? AND ({combined_where})
                ORDER BY serial_no ASC
                LIMIT 15
            """
            params.insert(0, ward_filter)
            
        cur.execute(sql, params)

    matches = cur.fetchall()
    
    if not matches:
        st.warning(f"No statutory records found matching '{search_query}'. Please verify spelling.")
    else:
        st.markdown(f"<div style='font-size: 11px; font-weight: 800; color: #475569; margin-top: 4px; margin-bottom: 8px; text-transform: uppercase;'>ELECTOR RECORDS RETRIEVED: {len(matches)} RECORD(S)</div>", unsafe_allow_html=True)
        
        for serial_no, ward_no, voter_name, relation_name in matches:
            cur.execute("""
                SELECT serial_no, ward_no, voter_name, relation_name 
                FROM voters 
                WHERE serial_no IN (?, ?)
                ORDER BY serial_no ASC
            """, (serial_no - 1, serial_no + 1))
            adjacent = {row[0]: row for row in cur.fetchall()}
            
            prev_row = adjacent.get(serial_no - 1)
            next_row = adjacent.get(serial_no + 1)
            
            rel_display = relation_name if relation_name else 'N/A'
            
            if prev_row:
                prev_html = f"""<div class="adjacent-row">
<div><span class="adj-sl">↑ #{prev_row[0]}</span><span class="adj-name">{prev_row[2]}</span></div>
<div class="adj-meta">{prev_row[3]} &bull; {prev_row[1].upper()}</div>
</div>"""
            else:
                prev_html = """<div class="adj-boundary">↑ Part Boundary: Start of Electoral Roll</div>"""

            if next_row:
                next_html = f"""<div class="adjacent-row">
<div><span class="adj-sl">↓ #{next_row[0]}</span><span class="adj-name">{next_row[2]}</span></div>
<div class="adj-meta">{next_row[3]} &bull; {next_row[1].upper()}</div>
</div>"""
            else:
                next_html = """<div class="adj-boundary">↓ Part Boundary: End of Electoral Roll</div>"""

            full_card_html = f"""<div class="gov-elector-card">
<div class="card-top">
<span class="ward-statutory-tag">PART SECTION: {ward_no.upper()}</span>
<span class="status-active-pill">VERIFIED ELECTOR</span>
</div>
<div class="card-body">
<div style="flex: 1; min-width: 0;">
<div class="elector-name">{voter_name}</div>
<div class="relation-row">Relation (F/H): <strong>{rel_display}</strong></div>
</div>
<div class="serial-ingot">
<span class="serial-caption">ROLL SL NO</span>
<span class="serial-number">#{serial_no}</span>
</div>
</div>
<div class="gov-perforation">
<span class="perforation-title">Adjacent Roll Entries (సమీప ఓటర్ల జాబితా)</span>
<span class="counterfoil-label">POLLING COUNTERFOIL</span>
</div>
<div class="adjacent-table">
{prev_html}
{next_html}
</div>
</div>"""

            st.markdown(full_card_html, unsafe_allow_html=True)
else:
    st.info("Enter an elector name, relation name, or serial number to inspect statutory roll records.")
