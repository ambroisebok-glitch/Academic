from pathlib import Path

import streamlit as st

st.set_page_config(page_title="MémoFlow", page_icon="📄", layout="wide")

# Masque l'habillage Streamlit et fait occuper tout l'écran au cadre
st.html("""<style>
header[data-testid=stHeader],footer,[data-testid=stToolbar]{display:none}
.block-container{padding:0;max-width:100%}
[data-testid=stMain]{overflow:hidden}
iframe{display:block;width:100%;height:100vh!important;height:100dvh!important;border:0}
</style>""")

fichier = Path(__file__).parent / "index.html"
if not fichier.exists():
    st.error(f"Fichier introuvable : {fichier.name} doit se trouver dans le même dossier que ce script.")
    st.stop()

page = fichier.read_text(encoding="utf-8")

# Les liens du menu font défiler la page au lieu de recharger le cadre
MENU = """<script>
document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
  e.preventDefault();
  const id = a.getAttribute('href');
  const cible = (id.length > 1 && document.querySelector(id)) || document.querySelector('.app');
  if (cible) cible.scrollIntoView();
}));
</script>"""

# Insertion juste avant le dernier </body> uniquement
avant, balise, apres = page.rpartition("</body>")
page = f"{avant}{MENU}{balise}{apres}" if balise else page + MENU

# 900 sert de hauteur de secours si le CSS ci-dessus ne s'applique pas
if hasattr(st, "iframe"):
    st.iframe(page, height=900)
else:  # versions plus anciennes de Streamlit
    import streamlit.components.v1 as components
    components.html(page, height=900)
