
import streamlit as st
import spacy
import html

# Load NLP model
nlp = spacy.load("en_core_web_sm")

# Add custom organization rule for KIT
if "entity_ruler" not in nlp.pipe_names:
    ruler = nlp.add_pipe("entity_ruler", before="ner")
    ruler.add_patterns([
        {"label": "ORG", "pattern": "KIT"}
    ])

# Page configuration
st.set_page_config(
    page_title="NER - Smart Text Analyzer",
    page_icon="🧠",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #F4F7FC;
}
.main-title {
    text-align: center;
    color: #173B65;
    font-size: 38px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #64748B;
    font-size: 17px;
}
.result-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    margin-bottom: 12px;
}
.entity {
    padding: 5px 9px;
    border-radius: 6px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Website heading
st.markdown(
    '<div class="main-title">🧠 NER - Smart Text Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Named Entity Recognition using Natural Language Processing</div>',
    unsafe_allow_html=True
)

st.divider()

st.subheader("✍️ Enter Your Text")

text = st.text_area(
    "Enter a sentence or paragraph:",
    placeholder="Example: Ravi studies at KIT in Coimbatore.",
    height=150
)

analyze = st.button("🔍 Analyze Text", use_container_width=True)

if analyze:

    if not text.strip():
        st.warning("Please enter some text first.")

    else:
        doc = nlp(text)

        categories = {
            "Person": [],
            "Organization": [],
            "Location": []
        }

        labels = {
            "PERSON": "Person",
            "ORG": "Organization",
            "GPE": "Location",
            "LOC": "Location"
        }

        for ent in doc.ents:
            category = labels.get(ent.label_)

            if category:
                categories[category].append(ent.text)

        st.divider()
        st.subheader("📊 Analysis Results")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("People", len(categories["Person"]))

        with col2:
            st.metric("Organizations", len(categories["Organization"]))

        with col3:
            st.metric("Locations", len(categories["Location"]))

        st.subheader("🏷️ Extracted Entities")

        for category, values in categories.items():

            with st.container(border=True):
                st.markdown(f"**{category}**")

                if values:
                    st.write(", ".join(dict.fromkeys(values)))
                else:
                    st.write("No entities found.")

        # Highlight identified entities
        st.subheader("✨ Highlighted Text")

        colors = {
            "PERSON": "#DCEBFF",
            "ORG": "#D9FBE5",
            "GPE": "#FFE8C2",
            "LOC": "#FFE8C2"
        }

        highlighted = ""
        last = 0

        for ent in doc.ents:
            if ent.label_ in labels:
                highlighted += html.escape(text[last:ent.start_char])
                color = colors[ent.label_]

                highlighted += (
                    f'<span style="background-color:{color};'
                    f'padding:4px;border-radius:5px;">'
                    f'{html.escape(ent.text)}'
                    f' <b>({labels[ent.label_]})</b></span>'
                )

                last = ent.end_char

        highlighted += html.escape(text[last:])

        st.markdown(
            f'<div style="background:white;padding:20px;'
            f'border-radius:10px;line-height:2;">'
            f'{highlighted}</div>',
            unsafe_allow_html=True
        )

        st.success("Text analysis completed successfully!")

st.divider()

st.markdown(
    "<center>NER Smart Text Analyzer | Powered by Python and spaCy</center>",
    unsafe_allow_html=True
)
