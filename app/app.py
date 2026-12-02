"""Student Stress Check: entry point with native top navigation and ambient particles."""
import sys
from pathlib import Path

import streamlit as st

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))  # project root, for `src`
sys.path.append(str(HERE))         # app folder, for `ui`

st.set_page_config(
    page_title="Student Stress Check",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

from ui import inject_css, render_particles  # noqa: E402

inject_css()
render_particles()

pages = [
    st.Page("views/self_check.py", title="Self-Check", icon=":material/park:", default=True),
    st.Page("views/insights.py", title="Campus Insights", icon=":material/bar_chart:"),
    st.Page("views/about.py", title="About", icon=":material/info:"),
]

navigation = st.navigation(pages, position="top")
navigation.run()
