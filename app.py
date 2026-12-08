import streamlit as st
from search import search_resources, data

# Page settings
st.set_page_config(
    page_title="First Gen Resource Finder",
    layout="centered"
)

# Customize the header
st.markdown("""
<style>
    .header {
        background-color: #13294B;
        padding: 32px;
        border-radius: 12px;
        border-bottom: 5px solid #FF5F05;
        margin-bottom: 24px;
    }
    .header h1 {
        color: white;
        font-size: 32px;
        margin: 8px 0;
    }
    .header p {
        color: #E2E8F0;
        font-size: 16px;
    }
    .university {
        color: #FFB38A;
        font-size: 12px;
        font-weight: bold;
        letter-spacing: 1px;
    }
</style>

<div class="header">
    <div class="university">
        UNIVERSITY OF ILLINOIS URBANA-CHAMPAIGN
    </div>
    <h1>First Gen Resource Finder</h1>
    <p>Navigating college shouldn't mean figuring
    everything out on your own.</p>
</div>
""", unsafe_allow_html=True)

# Search bar
st.subheader("What can we help you find?")

with st.form("search_form"):
    query = st.text_input(
        "Search campus resources",
        placeholder="I need help paying for college",
        label_visibility="collapsed"
    )
    submitted = st.form_submit_button(
        "Search", type="primary", use_container_width=True
    )

# Allow students to browse by category
st.subheader("Explore by category")

category = st.selectbox(
    "Select a category",
    ["All resources"] + sorted(data["category"].unique()),
    label_visibility="collapsed"
)

# Find relevant resources
if query.strip():
    results = search_resources(query, top_k=len(data))

    if category != "All resources":
        results = results[results["category"] == category]

    results = results.head(5)

elif category != "All resources":
    results = data[data["category"] == category]

else:
    results = None

# Display resource cards
if results is not None:
    st.subheader("Resources")

    if results.empty:
        st.warning(
            "No matching resources found. "
            "Try another search or category."
        )
    else:
        st.caption(f"{len(results)} resources found")

        for _, resource in results.iterrows():
            with st.container(border=True):
                st.subheader(resource["title"])
                st.caption(resource["category"])
                st.write(resource["description"])
                st.link_button("Visit website", resource["url"])

else:
    st.markdown("**Not sure what to search for?**")
    st.write("Try one of these searches:")
    st.markdown("""
    - I need help finding an internship
    - I can't afford groceries
    - I'm struggling with calculus
    - My laptop broke
    - I need help paying tuition
    """)

# Personal motivation behind the project
st.divider()

with st.expander("Why I Created This"):
    st.write(
        "As a first-generation college student at UIUC, "
        "I've realized that finding the right resources "
        "isn't always easy, especially when you don't know "
        "what questions to ask or who to reach out to. "
        "I created this website to make campus resources "
        "more accessible and help students navigate college "
        "with a little more confidence."
    )

# Footer
st.divider()

st.caption(
    "Created by Emily Amezcua-Bravo | CS 410: Text Information Systems"
)

st.caption(
    "An independent student project, not an official university website."
)