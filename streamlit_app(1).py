from pathlib import Path
import streamlit as st

st.set_page_config(page_title="MémoFlow", page_icon="📄", layout="wide")
st.html("<style>header[data-testid=stHeader],footer{display:none}.block-container{padding:0;max-width:100%}</style>")

page = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")

# Les liens du menu font défiler la page au lieu de recharger le cadre
menu = """<script>
document.querySelectorAll('nav a').forEach(a => a.onclick = e => {
  e.preventDefault();
  const cible = document.querySelector(a.getAttribute('href').length > 1 ? a.getAttribute('href') : '.app');
  cible.scrollIntoView({behavior: 'smooth'});
});
</script></body>"""

st.iframe(page.replace("</body>", menu), height=900)
