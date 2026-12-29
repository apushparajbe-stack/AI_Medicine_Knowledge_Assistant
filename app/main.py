import streamlit as st
from app.retrieval import MedicineKnowledgeBase
from app.safety import safety_message

st.set_page_config(page_title="Medicine Knowledge Assistant", page_icon="🩺", layout="wide")
st.title("🩺 AI Medicine Knowledge Assistant")
st.caption("Educational document search • Grounded in the supplied Essential Medicines List PDF")

st.warning(
    "This is a learning prototype, not a medical device. It does not diagnose illness, "
    "recommend a medicine to take, calculate doses, or replace a doctor/pharmacist. "
    "The source PDF is a 2013 list and may be outdated."
)

@st.cache_resource
def load_kb():
    return MedicineKnowledgeBase()

st.markdown("### Describe your concern or search the document")
query = st.text_area("Enter symptoms or a medicine/topic to search", placeholder="Example: headache and fever; or search for paracetamol", height=100)
top_k = st.slider("Number of document passages", 1, 8, 5)

if st.button("Search the PDF", type="primary", disabled=not query.strip()):
    urgent = safety_message(query)
    if urgent:
        st.error(urgent)
    else:
        with st.spinner("Searching the PDF..."):
            try:
                kb = load_kb()
                results = kb.search(query, top_k=top_k)
            except Exception as exc:
                st.error(f"Could not load the knowledge base: {exc}")
                st.info("First run `python -m app.ingest` from the project folder, then restart the app.")
                st.stop()
        st.subheader("Relevant passages from the PDF")
        st.info("These are document matches only. A match does not mean a medicine is suitable for your symptoms.")
        for rank, result in enumerate(results, start=1):
            with st.expander(f"Result {rank} — PDF page {result['page']} — similarity {result['score']:.3f}", expanded=(rank == 1)):
                st.write(result["text"])
                st.caption(f"Source: Essential Medicines List, Government of NCT of Delhi (2013), PDF page {result['page']}.")
        st.markdown("**Next step:** Discuss symptoms and any medicine options with a qualified doctor or pharmacist, especially for children, pregnancy, chronic conditions, allergies, or existing medicines.")

st.divider()
st.caption("The source document lists essential medicines, formulations and strengths. It does not provide enough patient-specific information to select treatment from symptoms alone.")
