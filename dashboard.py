"""
dashboard.py
----------------------------------------------------------
AI Daily News Agent Dashboard
Section A1
----------------------------------------------------------
"""

import os
import sqlite3
from datetime import datetime

import pandas as pd
import streamlit as st

from logger import logger
from config import (
    DATABASE_PATH,
    REPORT_FOLDER
)

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI Daily News Agent",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# DATABASE CONNECTION
# =====================================================

@st.cache_resource
def get_connection():
    return sqlite3.connect(
        DATABASE_PATH,
        check_same_thread=False
    )


conn = get_connection()

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def run_query(query, params=()):
    """
    Execute SQL query and return DataFrame.
    """
    return pd.read_sql_query(
        query,
        conn,
        params=params
    )


def total_articles():
    df = run_query(
        "SELECT COUNT(*) AS total FROM news"
    )
    return int(df.iloc[0]["total"])


def latest_articles(limit=10):
    return run_query(
        """
        SELECT
            title,
            source,
            category,
            published
        FROM news
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,)
    )


def category_statistics():
    return run_query(
        """
        SELECT
            category,
            COUNT(*) AS total
        FROM news
        GROUP BY category
        ORDER BY total DESC
        """
    )


def latest_report():
    if not os.path.exists(REPORT_FOLDER):
        return None

    pdfs = [
        f for f in os.listdir(REPORT_FOLDER)
        if f.endswith(".pdf")
    ]

    if not pdfs:
        return None

    pdfs.sort(reverse=True)

    return pdfs[0]


logger.info("Dashboard Loaded")

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown(
    """
<style>

.main{
    background:#f5f7fa;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

.metric-card{
    background:white;
    padding:18px;
    border-radius:12px;
    border:1px solid #dddddd;
    box-shadow:0 2px 8px rgba(0,0,0,.08);
}

.sidebar-title{
    font-size:28px;
    font-weight:bold;
    color:#1f77b4;
}

.small-text{
    color:gray;
    font-size:13px;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:40px;
}

</style>
""",
    unsafe_allow_html=True
)

# =====================================================
# SESSION STATE
# =====================================================

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

if "agent_status" not in st.session_state:
    st.session_state.agent_status = "🟢 Ready"

if "last_run" not in st.session_state:
    st.session_state.last_run = "Never"

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown(
        "<div class='sidebar-title'>📰 AI News Agent</div>",
        unsafe_allow_html=True
    )

    st.caption("Industry Level AI Automation")

    st.divider()

    page = st.radio(

        "Navigation",

        [

            "🏠 Dashboard",

            "📰 Today's News",

            "📊 Statistics",

            "📄 Reports",

            "🔍 Search",

            "⚙ Settings"

        ]

    )

    st.session_state.page = page

    st.divider()

    st.write("### Agent Status")

    st.success(st.session_state.agent_status)

    st.write("### Last Run")

    st.info(st.session_state.last_run)

    st.write("### Current Time")

    st.write(
        datetime.now().strftime(
            "%d %B %Y\n\n%I:%M:%S %p"
        )
    )

    st.divider()

    st.caption("Version 1.0")

# =====================================================
# PAGE HEADER
# =====================================================

st.title("📰 AI Daily News Agent")

st.caption(
    "Daily Automated News Collection, AI Summarization, PDF Generation, Email & Telegram Delivery"
)

st.divider()

# =====================================================
# FOOTER
# =====================================================

st.markdown(
    """
<div class="footer">
AI Daily News Agent © 2026
</div>
""",
    unsafe_allow_html=True
)

# =====================================================
# KPI DASHBOARD
# =====================================================

import glob

st.subheader("📊 Dashboard Overview")

total_news = total_articles()

category_df = category_statistics()

total_categories = len(category_df)

report_count = len(glob.glob(os.path.join(REPORT_FOLDER, "*.pdf")))

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "📰 Total Articles",
        total_news
    )

with col2:

    st.metric(
        "📂 Categories",
        total_categories
    )

with col3:

    st.metric(
        "📄 Reports",
        report_count
    )

with col4:

    st.metric(
        "🟢 Status",
        "Running"
        if st.session_state.agent_status == "🟢 Ready"
        else "Stopped"
    )

st.divider()

# =====================================================
# LAST RUN
# =====================================================

left, right = st.columns([3, 1])

with left:

    st.info(
        f"**Last Run :** {st.session_state.last_run}"
    )

with right:

    st.success(
        datetime.now().strftime("%I:%M:%S %p")
    )

st.divider()
# =====================================================
# RUN AI NEWS AGENT
# =====================================================

from streamlit_autorefresh import st_autorefresh
from services.workflow import run_news_agent

st.subheader("🚀 AI News Agent Controls")

col1, col2, col3 = st.columns(3)

# -----------------------------------------------------
# Run Button
# -----------------------------------------------------

with col1:

    if st.button(
        "▶ Run AI News Agent",
        type="primary",
        use_container_width=True
    ):

        try:

            st.session_state.agent_status = "🟡 Running..."

            with st.spinner("Fetching latest news..."):

                run_news_agent()

            st.session_state.agent_status = "🟢 Ready"

            st.session_state.last_run = datetime.now().strftime(
                "%d %B %Y %I:%M:%S %p"
            )

            st.toast(
                "✅ AI News Agent completed successfully!",
                icon="🎉"
            )

            st.success(
                "News fetched, summarized, PDF generated, Email & Telegram sent."
            )

        except Exception as e:

            st.session_state.agent_status = "🔴 Error"

            st.error(f"Workflow failed:\n\n{e}")

            logger.exception(e)

# -----------------------------------------------------
# Manual Refresh
# -----------------------------------------------------

with col2:

    if st.button(
        "🔄 Refresh Dashboard",
        use_container_width=True
    ):

        st.rerun()

# -----------------------------------------------------
# Auto Refresh
# -----------------------------------------------------

with col3:

    auto_refresh = st.toggle(
        "⚡ Auto Refresh",
        value=False
    )

# -----------------------------------------------------
# Auto Refresh Logic
# -----------------------------------------------------

if auto_refresh:

    refresh_interval = st.selectbox(

        "Refresh Every",

        [

            "30 Seconds",

            "1 Minute",

            "5 Minutes"

        ],

        index=1

    )

    interval = {

        "30 Seconds": 30,

        "1 Minute": 60,

        "5 Minutes": 300

    }[refresh_interval]

    st.caption(f"Dashboard refreshes every {refresh_interval}")

    st_autorefresh(

        interval=interval * 1000,

        key="dashboard_refresh"

    )