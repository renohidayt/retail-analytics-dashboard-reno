import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt 
from wordcloud import WordCloud 
import utils

# --- 1. CONFIGURATION ---
st.set_page_config(
    page_title="Retail Analytics Dashboard - M. Reno Hidayat",
    layout="wide",
    page_icon="📊",
    initial_sidebar_state="expanded"
)

# --- 2. MODERN PROFESSIONAL CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&family=Inter:wght@400;500;600&display=swap');
    
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    :root {
        --primary-bg: #0A0A0A;
        --secondary-bg: #151515;
        --card-bg: #1A1A1A;
        --border-color: #2A2A2A;
        --accent-blue: #3B82F6;
        --accent-purple: #8B5CF6;
        --text-primary: #FFFFFF;
        --text-secondary: #A3A3A3;
        --text-muted: #737373;
        --success: #10B981;
        --warning: #F59E0B;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0A0A0A 0%, #1A1A1A 100%);
        font-family: 'Inter', sans-serif;
        color: var(--text-primary);
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #151515 0%, #0F0F0F 100%);
        border-right: 1px solid var(--border-color);
    }
    
    [data-testid="stSidebar"] > div:first-child {
        padding: 2rem 1.5rem;
    }
    
    /* Profile Card */
    .profile-card {
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
        border: 1px solid rgba(59, 130, 246, 0.2);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(59, 130, 246, 0.1);
    }
    
    .profile-header {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-bottom: 1rem;
    }
    
    .profile-avatar {
        width: 60px;
        height: 60px;
        background: linear-gradient(135deg, var(--accent-blue), var(--accent-purple));
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        font-weight: 700;
        color: white;
    }
    
    .profile-info {
        flex: 1;
    }
    
    .profile-name {
        font-family: 'Poppins', sans-serif;
        font-size: 1.1rem;
        font-weight: 600;
        color: var(--text-primary);
        margin-bottom: 0.25rem;
    }
    
    .profile-nim {
        font-size: 0.85rem;
        color: var(--text-secondary);
        font-weight: 500;
    }
    
    .profile-role {
        display: inline-block;
        background: rgba(59, 130, 246, 0.1);
        border: 1px solid rgba(59, 130, 246, 0.3);
        padding: 0.4rem 0.8rem;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 600;
        color: var(--accent-blue);
        margin-top: 0.75rem;
    }
    
    /* Header Section */
    .dashboard-header {
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
        border: 1px solid var(--border-color);
        border-radius: 16px;
        padding: 2rem;
        margin-bottom: 2rem;
    }
    
    .header-top {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        margin-bottom: 1rem;
    }
    
    .header-title {
        font-family: 'Poppins', sans-serif;
        font-size: 2rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
        background: linear-gradient(135deg, #3B82F6, #8B5CF6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .header-subtitle {
        font-size: 1rem;
        color: var(--text-secondary);
        font-weight: 400;
    }
    
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        background: rgba(16, 185, 129, 0.1);
        border: 1px solid rgba(16, 185, 129, 0.3);
        padding: 0.5rem 1rem;
        border-radius: 8px;
        font-size: 0.875rem;
        font-weight: 600;
        color: var(--success);
    }
    
    .status-dot {
        width: 8px;
        height: 8px;
        background: var(--success);
        border-radius: 50%;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    /* Stats Grid */
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin-top: 1.5rem;
    }
    
    .stat-card {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 1rem;
    }
    
    .stat-label {
        font-size: 0.75rem;
        color: var(--text-muted);
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.5rem;
    }
    
    .stat-value {
        font-family: 'Poppins', sans-serif;
        font-size: 1.25rem;
        font-weight: 700;
        color: var(--text-primary);
    }
    
    /* KPI Cards */
    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, var(--card-bg) 0%, #1F1F1F 100%);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 1.5rem;
        transition: all 0.3s ease;
    }
    
    div[data-testid="stMetric"]:hover {
        border-color: var(--accent-blue);
        box-shadow: 0 8px 24px rgba(59, 130, 246, 0.15);
        transform: translateY(-2px);
    }
    
    div[data-testid="stMetric"] label {
        font-size: 0.8rem !important;
        color: var(--text-muted) !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-family: 'Poppins', sans-serif !important;
        font-size: 1.75rem !important;
        font-weight: 700 !important;
        color: var(--text-primary) !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        background: transparent;
        border-bottom: 1px solid var(--border-color);
        padding-bottom: 0;
    }
    
    .stTabs [data-baseweb="tab"] {
        font-family: 'Poppins', sans-serif;
        font-weight: 500;
        font-size: 0.95rem;
        color: var(--text-secondary);
        background: transparent;
        border: none;
        padding: 1rem 1.5rem;
        border-radius: 8px 8px 0 0;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(180deg, rgba(59, 130, 246, 0.1) 0%, transparent 100%);
        color: var(--accent-blue) !important;
        border-bottom: 2px solid var(--accent-blue) !important;
    }
    
    /* Section Headers */
    h1, h2, h3 {
        font-family: 'Poppins', sans-serif !important;
        color: var(--text-primary) !important;
    }
    
    h3 {
        font-size: 1.25rem !important;
        font-weight: 600 !important;
        margin-bottom: 1rem !important;
    }
    
    /* Filter Section */
    .filter-section {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }
    
    .filter-label {
        font-family: 'Poppins', sans-serif;
        font-size: 0.85rem;
        font-weight: 600;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 0.75rem;
    }
    
    /* Download Button */
    .stDownloadButton button {
        background: linear-gradient(135deg, var(--accent-blue), var(--accent-purple)) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.75rem 1.5rem !important;
        font-family: 'Poppins', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
    }
    
    .stDownloadButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(59, 130, 246, 0.3) !important;
    }
    
    /* Selectbox & Input */
    .stSelectbox, .stDateInput {
        margin-bottom: 1rem;
    }
    
    .stSelectbox > div > div,
    .stDateInput > div > div {
        background: var(--secondary-bg) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 8px !important;
        color: var(--text-primary) !important;
    }
    
    /* Dataframe */
    [data-testid="stDataFrame"] {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        overflow: hidden;
    }
    
    /* Footer */
    .dashboard-footer {
        text-align: center;
        padding: 2rem 0 1rem 0;
        color: var(--text-muted);
        font-size: 0.85rem;
        font-weight: 500;
        border-top: 1px solid var(--border-color);
        margin-top: 3rem;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu, footer, header { visibility: hidden; }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--primary-bg);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--border-color);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #3A3A3A;
    }
</style>
""", unsafe_allow_html=True)

# --- 3. LOAD DATA ---
try:
    df = utils.load_data()
    rfm_df = utils.calculate_rfm(df)
except Exception as e:
    st.error(f"⚠️ Data Loading Error: {e}")
    st.stop()

# --- 4. SIDEBAR ---
with st.sidebar:
    st.markdown("""
    <div class="profile-card">
        <div class="profile-header">
            <div class="profile-avatar">MR</div>
            <div class="profile-info">
                <div class="profile-name">M. Reno Hidayat</div>
                <div class="profile-nim">220660121005</div>
            </div>
        </div>
        <div class="profile-role">Data Researcher</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="filter-section">', unsafe_allow_html=True)
    st.markdown('<div class="filter-label">📍 Region Filter</div>', unsafe_allow_html=True)
    sel_country = st.selectbox("", ['All Markets'] + sorted(df['Country'].unique().tolist()), label_visibility="collapsed")
    
    st.markdown('<div class="filter-label" style="margin-top: 1.5rem;">📅 Date Range</div>', unsafe_allow_html=True)
    date_range = st.date_input("", value=(df['Date'].min(), df['Date'].max()), label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div style="margin-top: 1.5rem;"></div>', unsafe_allow_html=True)
    csv = rfm_df.to_csv(index=False).encode('utf-8')

    st.markdown('<div class="dashboard-footer">Dashboard v2.0<br>Secure Connection</div>', unsafe_allow_html=True)

# --- 5. FILTER LOGIC ---
filtered_df = df.copy()
if sel_country != 'All Markets':
    filtered_df = filtered_df[filtered_df['Country'] == sel_country]
if len(date_range) == 2:
    filtered_df = filtered_df[(filtered_df['Date'] >= date_range[0]) & (filtered_df['Date'] <= date_range[1])]

# --- 6. DASHBOARD HEADER ---
st.markdown("""
<div class="dashboard-header">
    <div class="header-top">
        <div>
            <div class="header-title">Retail Analytics Dashboard</div>
            <div class="header-subtitle">Customer Behavior & RFM Segmentation Analysis</div>
        </div>
        <div class="status-badge">
            <span class="status-dot"></span>
            System Active
        </div>
    </div>
    <div class="stats-grid">
        <div class="stat-card">
            <div class="stat-label">Data Source</div>
            <div class="stat-value">UCI ML Repository</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Total Records</div>
            <div class="stat-value">{:,}</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Variables</div>
            <div class="stat-value">{} Dimensions</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">Unique Customers</div>
            <div class="stat-value">{:,}</div>
        </div>
    </div>
</div>
""".format(len(filtered_df), len(df.columns), filtered_df['CustomerID'].nunique()), unsafe_allow_html=True)

# --- 7. KPI METRICS ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Revenue", utils.format_currency(filtered_df['TotalAmount'].sum()), "Gross Sales")
with col2:
    st.metric("Transactions", f"{filtered_df['InvoiceNo'].nunique():,}", "Invoice Count")
with col3:
    st.metric("Avg Basket Value", f"£{filtered_df['TotalAmount'].mean():.2f}", "Per Transaction")
with col4:
    st.metric("Active Customers", f"{filtered_df['CustomerID'].nunique():,}", "Unique Users")

st.markdown("<br>", unsafe_allow_html=True)

# --- 8. ANALYSIS TABS ---
tab1, tab2, tab3, tab4 = st.tabs(["Trends Analysis", "Geographic Distribution", "Customer Segmentation", "Retention Cohort"])

with tab1:
    st.markdown("### Revenue Trends Over Time")
    daily = filtered_df.groupby('Date')['TotalAmount'].sum().reset_index()
    fig_trend = go.Figure()
    fig_trend.add_trace(go.Scatter(
        x=daily['Date'], 
        y=daily['TotalAmount'],
        mode='lines',
        fill='tozeroy',
        line=dict(color='#3B82F6', width=2),
        fillcolor='rgba(59, 130, 246, 0.1)'
    ))
    fig_trend.update_layout(
        template='plotly_dark',
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=400,
        margin=dict(l=0, r=0, t=40, b=0),
        font=dict(family='Poppins', color='#FFFFFF'),
        hovermode='x unified'
    )
    st.plotly_chart(fig_trend, use_container_width=True)
    
    col_a, col_b = st.columns([6, 4])
    with col_a:
        st.markdown("### Top 10 Products by Revenue")
        top = filtered_df.groupby('Description')['TotalAmount'].sum().nlargest(10).reset_index()
        fig_prod = px.bar(
            top, 
            x='TotalAmount', 
            y='Description', 
            orientation='h',
            color='TotalAmount',
            color_continuous_scale=['#1E293B', '#3B82F6', '#8B5CF6']
        )
        fig_prod.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            yaxis={'categoryorder': 'total ascending'},
            showlegend=False,
            height=400,
            font=dict(family='Poppins')
        )
        st.plotly_chart(fig_prod, use_container_width=True)
    
    with col_b:
        st.markdown("### Product Word Cloud")
        try:
            text = " ".join(desc for desc in filtered_df.Description.dropna())
            wordcloud = WordCloud(
                background_color='#1A1A1A',
                colormap='Blues',
                width=800,
                height=600,
                relative_scaling=0.5,
                min_font_size=10
            ).generate(text)
            fig_wc, ax = plt.subplots(figsize=(10, 8))
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis("off")
            fig_wc.patch.set_facecolor('#1A1A1A')
            st.pyplot(fig_wc)
        except:
            st.info("Insufficient data for word cloud generation")

with tab2:
    col_map, col_table = st.columns([7, 3])
    with col_map:
        st.markdown("### Global Revenue Distribution")
        map_df = filtered_df.groupby('Country_Map')['TotalAmount'].sum().reset_index()
        fig_map = px.choropleth(
            map_df,
            locations="Country_Map",
            locationmode='country names',
            color="TotalAmount",
            color_continuous_scale=["#1E293B", "#3B82F6", "#8B5CF6"],
            labels={'TotalAmount': 'Revenue'}
        )
        fig_map.update_layout(
            template='plotly_dark',
            geo=dict(
                bgcolor='rgba(0,0,0,0)',
                showframe=False,
                showcoastlines=True,
                coastlinecolor='#2A2A2A'
            ),
            paper_bgcolor='rgba(0,0,0,0)',
            height=500,
            font=dict(family='Poppins')
        )
        st.plotly_chart(fig_map, use_container_width=True)
    
    with col_table:
        st.markdown("### Revenue by Country")
        reg = filtered_df.groupby('Country')['TotalAmount'].sum().sort_values(ascending=False).reset_index()
        reg['Revenue'] = reg['TotalAmount'].apply(utils.format_currency)
        st.dataframe(
            reg[['Country', 'Revenue']].head(15),
            height=450,
            hide_index=True,
            use_container_width=True
        )

with tab3:
    st.markdown("### RFM Customer Segmentation")
    c1, c2 = st.columns(2)
    
    with c1:
        seg = rfm_df['Segment'].value_counts().reset_index()
        seg.columns = ['Segment', 'Count']
        fig_pie = px.pie(
            seg,
            values='Count',
            names='Segment',
            hole=0.6,
            color_discrete_sequence=['#3B82F6', '#8B5CF6', '#10B981', '#F59E0B', '#EF4444']
        )
        fig_pie.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Poppins'),
            height=400
        )
        fig_pie.update_traces(textinfo='percent+label', textfont_size=12)
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with c2:
        fig_scat = px.scatter(
            rfm_df,
            x='Recency',
            y='Monetary',
            color='Segment',
            log_x=True,
            log_y=True,
            opacity=0.7,
            color_discrete_sequence=['#3B82F6', '#8B5CF6', '#10B981', '#F59E0B', '#EF4444']
        )
        fig_scat.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Poppins'),
            height=400
        )
        st.plotly_chart(fig_scat, use_container_width=True)

with tab4:
    st.markdown("### Cohort Retention Analysis")
    st.caption("This heatmap shows the percentage of customers who return to make purchases in subsequent months")
    
    try:
        cohort_matrix = utils.calculate_cohort_matrix(df)
        fig_cohort = px.imshow(
            cohort_matrix,
            labels=dict(x="Month Number", y="Cohort Month", color="Retention Rate"),
            x=cohort_matrix.columns,
            y=cohort_matrix.index,
            color_continuous_scale=['#1E293B', '#3B82F6', '#10B981'],
            text_auto='.0%',
            aspect="auto"
        )
        fig_cohort.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            height=500,
            font=dict(family='Poppins')
        )
        st.plotly_chart(fig_cohort, use_container_width=True)
    except Exception as e:
        st.warning(f"⚠️ Insufficient data for cohort analysis: {e}")

st.markdown("""
<div class="dashboard-footer">
    <strong>Retail Analytics Dashboard</strong> | Developed by M. Reno Hidayat<br>
    Data Analysis & Visualization Project | 2026
</div>
""", unsafe_allow_html=True)
