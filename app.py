import streamlit as st
from reviewer.code_reviewer import CodeReviewer
import plotly.graph_objects as go
from reviewer.chat import ask_about_code

# ============================================
# Page Configuration
# ============================================

st.set_page_config(
    page_title="AI Powered Code Reviewer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

reviewer = CodeReviewer()
if "reviewed_code" not in st.session_state:
    st.session_state.reviewed_code = None

if "review" not in st.session_state:
    st.session_state.review = None

if "report" not in st.session_state:
    st.session_state.report = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# ============================================
# Custom CSS
# ============================================

st.markdown(
    """
<style>
:root{
  --bg:#0b1220;
  --card:#0f1726;
  --muted:#94a3b8;
  --accent:#3b82f6;
}
body, .main > div {
  background: linear-gradient(180deg, var(--bg) 0%, #071031 100%);
  color: #e6eef8;
}
.block-container{ padding-top:1.5rem; padding-left:1.5rem; padding-right:1.5rem }
.header-card{ background: linear-gradient(90deg, rgba(59,130,246,0.12), rgba(59,130,246,0.02)); padding:12px 18px; border-radius:8px; margin-bottom:10px }
.metric-card{ background:var(--card); padding:18px; border-radius:12px; border:1px solid rgba(255,255,255,0.03)}
.card-title{ color:var(--muted); font-size:12px }
.stButton>button{ width:100%; border-radius:10px; height:44px; font-weight:700 }
.stTextInput>div>div>input, textarea{ background:#071428; color:#e6eef8 }
.stFileUploader{ border-radius:8px }
.status-badge{ background:#071428; padding:6px 10px; border-radius:6px; border:1px solid rgba(255,255,255,0.03) }
.sidebar .stSelectbox, .sidebar .stCheckbox { margin-bottom:8px }
.footer-note{ color:var(--muted); font-size:12px; margin-top:12px }

/* Make Plotly charts blend */
.js-plotly-plot .plotly .bg { background: transparent !important }

@media (min-width: 1200px){ .block-container{ padding-left:3rem; padding-right:3rem } }
</style>
""",
    unsafe_allow_html=True
)

# ============================================
# Sidebar
# ============================================

with st.sidebar:

    st.markdown("<div class='header-card'><h2 style='margin:4px 0'>🤖 AI Code Reviewer</h2><div class='card-title'>Enterprise-ready automated code analysis</div></div>", unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("Inputs & Options")

    language = st.selectbox("Primary language (for syntax hints)", ["Auto-detect","Python","C/C++","Java","JavaScript","TypeScript","Go","C#"], index=0)

    model = st.selectbox("AI Model", ["Google Gemini (default)", "Gemini-Instruct", "Custom/Other"], index=0)

    depth = st.selectbox("Analysis depth", ["Quick","Standard","Comprehensive"], index=1)

    show_advanced = st.checkbox("Show advanced metrics (complexity, hotspots)", value=False)

    st.markdown("---")

    st.success("Powered by Google Gemini")

    st.info(
        "Upload code, ZIP projects or GitHub repositories "
        "to receive AI-powered code reviews."
    )

    st.markdown("---")

    st.caption("Version 2.0")

    st.markdown("<div class='footer-note'>Tip: Use 'Comprehensive' depth for full-project audits — this may take longer.</div>", unsafe_allow_html=True)

    # expose these globals into session_state for use across tabs
    st.session_state['ui_language'] = language
    st.session_state['ui_model'] = model
    st.session_state['ui_depth'] = depth
    st.session_state['ui_show_advanced'] = show_advanced

# ============================================
# Title
# ============================================

st.title("🤖 AI Powered Code Reviewer")

st.write(
    "Review your source code using **Google Gemini AI**."
)

# ============================================
# Dashboard
# ============================================
def display_score_gauge(review):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=review["overall_score"],
            number={"suffix": "/10"},
            title={"text": "Overall Score"},
            gauge={
                "axis": {"range": [0, 10]},
                "bar": {"color": "#3b82f6"},
                "steps": [
                    {"range": [0, 4], "color": "#ef4444"},
                    {"range": [4, 7], "color": "#f59e0b"},
                    {"range": [7, 10], "color": "#22c55e"},
                ],
            },
        )
    )

    fig.update_layout(height=320)

    st.plotly_chart(fig, use_container_width=True)
    
def display_radar_chart(review):

    labels = [
        "Security",
        "Performance",
        "Maintainability",
        "Readability"
    ]

    values = [
        review["security"],
        review["performance"],
        review["maintainability"],
        review["readability"]
    ]

    values.append(values[0])
    labels.append(labels[0])

    fig = go.Figure()

    fig.add_trace(
        go.Scatterpolar(
            r=values,
            theta=labels,
            fill="toself",
            name="Quality"
        )
    )

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10]
            )
        ),
        showlegend=False,
        height=420
    )

    st.plotly_chart(fig, use_container_width=True)



def display_dashboard(review):

    left, right = st.columns(2)

    with left:
        display_score_gauge(review)

    with right:
        display_radar_chart(review)

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("🐞 Bugs", review["bugs"])
    col2.metric("🔒 Security", f"{review['security']}/10")
    col3.metric("⚡ Performance", f"{review['performance']}/10")
    col4.metric("🛠 Maintainability", f"{review['maintainability']}/10")
    col5.metric("📖 Readability", f"{review['readability']}/10")

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("✅ Strengths")

        for item in review["strengths"]:
            st.success(item)

    with right:

        st.subheader("⚠ Weaknesses")

        for item in review["weaknesses"]:
            st.warning(item)

    st.subheader("💡 Recommendations")

    for item in review["recommendations"]:
        st.info(item)

    st.subheader("📝 Summary")

    st.write(review["summary"])
    
def chat_with_code():

    if "reviewed_code" not in st.session_state:
        return

    code = st.session_state.reviewed_code

    st.divider()
    st.subheader("💬 Chat With Your Code")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    prompt = st.chat_input("Ask anything about your code...")

    if prompt:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                answer = ask_about_code(code, prompt)

                st.markdown(answer)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

# ============================================
# Helper
# ============================================

def load_html(report_path):

    with open(
        report_path,
        "r",
        encoding="utf-8"
    ) as f:

        return f.read()


def feedback_widget():
    """Simple feedback widget to collect notes from reviewers."""
    if "feedbacks" not in st.session_state:
        st.session_state.feedbacks = []

    with st.expander("📝 Feedback / Notes", expanded=False):
        col1, col2 = st.columns([4,1])
        with col1:
            feedback_text = st.text_area("Share feedback, action items, or notes:", key="feedback_input")
        with col2:
            feedback_owner = st.text_input("Your name", key="feedback_name")
            if st.button("Submit", key="feedback_submit"):
                if feedback_text and feedback_text.strip():
                    st.session_state.feedbacks.append({"name": feedback_owner or "Anonymous", "text": feedback_text.strip()})
                    st.success("Thanks — feedback saved in session.")
                else:
                    st.warning("Please enter some feedback before submitting.")

        if st.session_state.feedbacks:
            st.markdown("**Previous feedback (this session):**")
            for fb in reversed(st.session_state.feedbacks[-5:]):
                st.write(f"- **{fb['name']}**: {fb['text']}")

    st.markdown("---")

# ============================================
# Tabs
# ============================================

tab1, tab2, tab3, tab4 = st.tabs([
    "📄 Upload File",
    "✍️ Paste Code",
    "📦 ZIP Project",
    "🌐 GitHub Repository"
])

# ============================================
# Upload File
# ============================================

with tab1:

    uploaded_file = st.file_uploader(
        "Choose a source code file",
        type=[
            "py",
            "cpp",
            "c",
            "java",
            "js",
            "ts",
            "go",
            "cs"
        ]
    )


    if uploaded_file is not None:

        st.session_state.reviewed_code = uploaded_file.getvalue().decode(
            "utf-8",
            errors="ignore"
        )

    if "reviewed_code" in st.session_state:

        code = st.session_state.reviewed_code

        st.subheader("Source Code")
        st.code(code)

        if st.button("🚀 Review Uploaded File",key = "upload_review"):

            try:
                with st.spinner("Analyzing code..."):

                    review = reviewer.review_text(code)

                    st.session_state.reviewed_code = code
                    st.session_state.review = review
                    st.session_state.report = reviewer.save_report(review)

            except Exception as e:
                st.error(str(e))

    if (
        "review" in st.session_state
        and st.session_state.review is not None
    ):

        review = st.session_state.review
        html = load_html(st.session_state.report)

        st.success("Review completed successfully!")

        display_dashboard(review)
        chat_with_code()

        col_run, col_spacer = st.columns([1,3])
        with col_run:
            if st.button("🔁 Re-run Analysis", key="rerun_upload"):
                try:
                    with st.spinner("Re-running analysis..."):
                        review = reviewer.review_text(code)
                        st.session_state.review = review
                        st.session_state.report = reviewer.save_report(review)
                        html = load_html(st.session_state.report)
                        st.success("Re-run complete")
                        display_dashboard(review)
                        chat_with_code()
                except Exception as e:
                    st.error(str(e))

        with st.expander("📄 Detailed HTML Report"):
            st.components.v1.html(html, height=700, scrolling=True)

        st.download_button(
            "📥 Download HTML Report",
            data=html,
            file_name="review.html",
            mime="text/html"
        )

        feedback_widget()

with tab2:

    code = st.text_area(
        "Paste your source code",
        height=450,
        placeholder="Paste your code here..."
    )

    if st.button(
        "🚀 Review Pasted Code",
        key="paste_review"
    ):

        if not code.strip():
            st.warning("Please paste some code first.")

        else:

            try:

                with st.spinner("Analyzing code..."):

                    review = reviewer.review_text(code)

                    st.session_state.reviewed_code = code
                    st.session_state.review = review
                    st.session_state.report = reviewer.save_report(review)

                    report = st.session_state.report

                html = load_html(report)

                st.success("Review completed successfully!")

                display_dashboard(review)
                chat_with_code()

                col_run, col_spacer = st.columns([1,3])
                with col_run:
                    if st.button("🔁 Re-run Analysis", key="rerun_paste"):
                        try:
                            with st.spinner("Re-running analysis..."):
                                review = reviewer.review_text(code)
                                st.session_state.review = review
                                st.session_state.report = reviewer.save_report(review)
                                report = st.session_state.report
                                html = load_html(report)
                                st.success("Re-run complete")
                                display_dashboard(review)
                                chat_with_code()
                        except Exception as e:
                            st.error(str(e))

                with st.expander("📄 Detailed HTML Report"):

                    st.components.v1.html(
                        html,
                        height=700,
                        scrolling=True
                    )

                st.download_button(
                    "📥 Download HTML Report",
                    data=html,
                    file_name="review.html",
                    mime="text/html",
                    key="paste_download"
                )

                feedback_widget()

            except Exception as e:

                st.error(str(e))
                
                
with tab3:

    st.subheader("📦 Upload a ZIP Project")

    st.write(
        "Upload an entire project and let Gemini review it."
    )

    zip_file = st.file_uploader(
        "Choose ZIP File",
        type=["zip"]
    )

    if zip_file:

        st.success(f"Selected: {zip_file.name}")

        if st.button(
            "🚀 Review ZIP Project",
            key="zip_review"
        ):

            try:

                progress = st.progress(0)

                with st.spinner("Extracting project..."):

                    progress.progress(20)

                    review = reviewer.review_zip(zip_file)

                    progress.progress(70)

                    report = reviewer.save_report(review)

                    progress.progress(100)

                html = load_html(report)

                st.success("Project reviewed successfully!")

                display_dashboard(review)

                col_run, col_spacer = st.columns([1,3])
                with col_run:
                    if st.button("🔁 Re-run Project Analysis", key="rerun_zip"):
                        try:
                            with st.spinner("Re-running project analysis..."):
                                progress = st.progress(0)
                                progress.progress(20)
                                review = reviewer.review_zip(zip_file)
                                progress.progress(70)
                                report = reviewer.save_report(review)
                                progress.progress(100)
                                html = load_html(report)
                                st.session_state.review = review
                                st.session_state.report = report
                                st.success("Re-run complete")
                                display_dashboard(review)
                        except Exception as e:
                            st.error(str(e))

                with st.expander("📄 Detailed HTML Report"):

                    st.components.v1.html(
                        html,
                        height=700,
                        scrolling=True
                    )

                st.download_button(
                    "📥 Download HTML Report",
                    data=html,
                    file_name="zip_review.html",
                    mime="text/html",
                    key="zip_download"
                )

                feedback_widget()

            except Exception as e:

                st.error(str(e))
                

# ============================================
# GitHub Repository
# ============================================

with tab4:

    st.subheader("🌐 Review a GitHub Repository")

    st.write(
        "Enter a public GitHub repository URL and let Gemini review the project."
    )

    repo_url = st.text_input(
        "Repository URL",
        placeholder="https://github.com/username/repository"
    )

    if st.button(
        "🚀 Review Repository",
        key="github_review"
    ):

        if not repo_url.strip():

            st.warning("Please enter a GitHub repository URL.")

        else:

            try:

                progress = st.progress(0)

                status = st.empty()

                status.info("🔄 Cloning repository...")

                progress.progress(20)

                with st.spinner("Analyzing repository..."):

                    review, files = reviewer.review_github(repo_url)

                progress.progress(70)

                status.info("📝 Generating report...")

                report = reviewer.save_report(review)

                progress.progress(100)

                status.success("✅ Repository analyzed successfully!")

                html = load_html(report)

                # ===============================
                # Repository Statistics
                # ===============================

                st.success("🎉 Review Completed!")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "📂 Files Reviewed",
                        len(files)
                    )

                with col2:
                    repo_name = repo_url.rstrip("/").split("/")[-1]
                    st.metric(
                        "📦 Repository",
                        repo_name
                    )

                st.divider()

                display_dashboard(review)

                col_run, col_spacer = st.columns([1,3])
                with col_run:
                    if st.button("🔁 Re-run Repository Analysis", key="rerun_github"):
                        try:
                            with st.spinner("Re-running repository analysis..."):
                                progress = st.progress(0)
                                progress.progress(20)
                                review, files = reviewer.review_github(repo_url)
                                progress.progress(70)
                                report = reviewer.save_report(review)
                                progress.progress(100)
                                html = load_html(report)
                                st.session_state.review = review
                                st.session_state.report = report
                                st.success("Re-run complete")
                                # update local variables
                        except Exception as e:
                            st.error(f"❌ {e}")

                st.subheader("📄 Reviewed Files")

                with st.expander(
                    f"Show {len(files)} files",
                    expanded=False
                ):

                    for file in files:
                        st.code(file)

                st.subheader("📋 HTML Report")

                st.components.v1.html(
                    html,
                    height=700,
                    scrolling=True
                )

                st.download_button(
                    "📥 Download HTML Report",
                    data=html,
                    file_name=f"{repo_name}_review.html",
                    mime="text/html"
                )

                feedback_widget()

            except Exception as e:

                st.error(f"❌ {e}")
                
                