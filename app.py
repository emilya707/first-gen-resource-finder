import streamlit as st
from search import search_resources, data

# Page settings
st.set_page_config(
    page_title="First Gen Resource Finder",
    layout="centered"
)

# Customize the website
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

    .section-description {
        font-size: 15px;
        line-height: 1.5;
    }

    div[data-testid="stButton"] button {
        min-height: 45px;
        border-radius: 8px;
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

# Initialize search and browsing state
if "search_query" not in st.session_state:
    st.session_state.search_query = ""

if "selected_category" not in st.session_state:
    st.session_state.selected_category = "All resources"

if "selected_section" not in st.session_state:
    st.session_state.selected_section = None

# Update the search when an example is selected
def select_query(question):
    st.session_state.search_query = question
    st.session_state.selected_category = "All resources"
    st.session_state.selected_section = None

# Browse a group of related categories
def select_section(section):
    st.session_state.search_query = ""
    st.session_state.selected_category = "All resources"
    st.session_state.selected_section = section

# Reset search and browsing options
def clear_search():
    st.session_state.search_query = ""
    st.session_state.selected_category = "All resources"
    st.session_state.selected_section = None

# Clear the selected section when changing categories
def change_category():
    st.session_state.selected_section = None

# Group related categories for easier navigation
sections = {
    "New Student Essentials": {
        "description": "Prepare for move-in, Welcome Week, residence halls, and your first semester.",
        "categories": [
            "New Student & Move-In",
            "Family Resources"
        ]
    },

    "Find Your Community": {
        "description": "Explore cultural houses, student organizations, Greek life, and opportunities to meet people.",
        "categories": [
            "Cultural & Community",
            "Student Involvement",
            "First Generation",
            "Leadership"
        ]
    },

    "Academic Support": {
        "description": "Find tutoring, academic advising, study spaces, and official university policies.",
        "categories": [
            "Academic",
            "Academic Policies & Advising",
            "Libraries & Study Spaces",
            "Accessibility"
        ]
    },

    "Financial & Basic Needs": {
        "description": "Explore financial aid, food assistance, housing support, and emergency resources.",
        "categories": [
            "Financial",
            "Basic Needs",
            "Housing"
        ]
    },

    "Everyday Campus Life": {
        "description": "Navigate dining, campus buses, student IDs, technology, recreation, and safety.",
        "categories": [
            "Campus Life",
            "Transportation & Safety",
            "Technology"
        ]
    },

    "Career & Professional Development": {
        "description": "Find internships, campus jobs, career guidance, mentorship, and professional opportunities.",
        "categories": [
            "Career",
            "Leadership",
            "Study Abroad"
        ]
    },

    "Health & Well-Being": {
        "description": "Connect with physical health, mental health, accessibility, and student support services.",
        "categories": [
            "Health",
            "Mental Health",
            "Accessibility",
            "Legal"
        ]
    }
}

# Introduction
st.write(
    "Find campus resources for everything from your first day "
    "at Illinois to preparing for life after graduation. "
    "Designed with first-generation students in mind and "
    "open to all students."
)

st.caption(
    f"{len(data)} resources across "
    f"{data['category'].nunique()} categories"
)

# Search bar
st.subheader("What can we help you find?")

with st.form("search_form"):
    query = st.text_input(
        "Search campus resources",
        placeholder="Can I use Dining Dollars on Green Street?",
        label_visibility="collapsed",
        key="search_query"
    )

    submitted = st.form_submit_button(
        "Search",
        type="primary",
        use_container_width=True
    )

if submitted:
    st.session_state.selected_section = None

# Allow students to browse by individual category
category = st.selectbox(
    "Explore by category",
    ["All resources"] + sorted(data["category"].unique()),
    key="selected_category",
    on_change=change_category
)

# Determine which resources to display
results = None
results_heading = "Resources"

if query.strip():
    results = search_resources(query, top_k=len(data))

    if category != "All resources":
        results = results[results["category"] == category]

    results = results.head(5)
    results_heading = "Search Results"

elif st.session_state.selected_section:
    section = st.session_state.selected_section

    results = data[
        data["category"].isin(sections[section]["categories"])
    ]

    results_heading = section

elif category != "All resources":
    results = data[data["category"] == category]
    results_heading = category

# Display matching resources
if results is not None:

    heading_col, button_col = st.columns([3, 1])

    with heading_col:
        st.subheader(results_heading)

    with button_col:
        st.button(
            "Clear",
            on_click=clear_search,
            use_container_width=True
        )

    if results.empty:
        st.warning(
            "No matching resources found. Try using different "
            "keywords or browsing another category."
        )

    else:
        st.caption(f"{len(results)} resources found")

        for _, resource in results.iterrows():
            with st.container(border=True):
                st.subheader(resource["title"])
                st.caption(resource["category"])
                st.write(resource["description"])
                st.link_button(
                    "Visit website",
                    resource["url"]
                )

# Display homepage when no search is active
else:

    st.subheader("Not sure what to search for?")

    st.write(
        "Start with a question you might have about "
        "living, studying, or getting involved at Illinois."
    )

    # Clickable example searches
    example_queries = [
        "Can I use Dining Dollars on Green Street?",
        "Can I study at Grainger if I'm not an engineering student?",
        "Can I rent an iOLab?",
        "Do I have to pay to use campus buses?",
        "Where can I get free professional headshots?",
        "What should I bring on move-in day?",
        "How do I find my community on campus?",
        "I need help paying for college"
    ]

    for question in example_queries:
        st.button(
            question,
            key=f"example_{question}",
            on_click=select_query,
            args=(question,),
            use_container_width=True
        )

    st.divider()

    # Homepage browsing sections
    st.subheader("Explore Campus Resources")

    st.write(
        "Browse resources based on what you need, "
        "even if you don't know exactly what to search for."
    )

    section_names = list(sections.keys())

    for i in range(0, len(section_names), 2):

        columns = st.columns(2)

        for column, section in zip(
            columns, section_names[i:i + 2]
        ):

            with column:
                with st.container(border=True):

                    st.markdown(f"**{section}**")

                    st.write(
                        sections[section]["description"]
                    )

                    st.button(
                        "Explore resources",
                        key=f"section_{section}",
                        on_click=select_section,
                        args=(section,),
                        use_container_width=True
                    )

# Explain the purpose and limitations of the website
st.divider()

with st.expander("About This Resource Finder"):

    st.write(
        "This website helps students discover relevant campus "
        "resources based on their questions and needs. "
        "It connects students with existing university offices, "
        "services, organizations, and information."
    )

    st.write(
        "This resource finder does not provide personalized "
        "academic, financial, medical, or legal advice. "
        "Students should contact the appropriate university "
        "office for guidance specific to their situation."
    )

    st.write(
        "Resource availability, eligibility requirements, "
        "policies, and operating hours may change. "
        "Please refer to the linked websites for the most "
        "current information."
    )

# Personal motivation behind the project
with st.expander("Why I Created This"):

    st.write(
        "As a first-generation college student at UIUC, "
        "I remember how nervous I was before arriving on campus. "
        "I had questions about move-in, campus life, and college "
        "in general, but I didn't always know who to ask."
    )

    st.write(
        "Throughout college, I've also realized how many "
        "resources are available that students may not know "
        "exist. Sometimes the hardest part is simply knowing "
        "where to look."
    )

    st.write(
        "I created this website to make those resources easier "
        "to discover and help students navigate their college "
        "experience with more confidence, regardless of their "
        "background or familiarity with the university."
    )

# Footer
st.divider()

st.caption(
    "Created by Emily Amezcua-Bravo | "
    "CS 410: Text Information Systems"
)

st.caption(
    "An independent student project, "
    "not an official university website."
)