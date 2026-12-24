from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title='有机化学知识图谱', layout='wide', initial_sidebar_state='collapsed')
st.markdown('''<style>.block-container{padding:0.5rem 1rem 0;max-width:none}iframe{border:0;min-height:75vh}</style>''', unsafe_allow_html=True)
root = Path(__file__).resolve().parent
page = st.radio('学习模块', ['完整思维导图', '人名反应专题'], horizontal=True, label_visibility='collapsed')
filename = 'index.html' if page == '完整思维导图' else 'reactions.html'
components.html((root / filename).read_text(encoding='utf-8'), height=850, scrolling=True)
