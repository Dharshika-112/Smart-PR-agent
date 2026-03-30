import streamlit as st
from crew.crew_setup import run_crew, generate_linkedin_post, generate_interview_questions
from utils.database import init_db, save_project
from utils.github_parser import get_repo_details
from utils.whatsapp import send_interview_questions

# ============================================
# HELPER FUNCTIONS
# ============================================

def extract_section(text, section_name):
    """Extract content between === SECTION === markers"""
    try:
        marker = f"=== {section_name.upper()} ==="
        start_idx = text.find(marker)
        if start_idx == -1:
            return None
        
        start_idx = text.find("\n", start_idx) + 1
        end_idx = text.find("===", start_idx)
        if end_idx == -1:
            end_idx = len(text)
        
        content = text[start_idx:end_idx].strip()
        return content if content else None
    except:
        return None

# ============================================
# PAGE SETUP
# ============================================

st.set_page_config(
    page_title="Multi-Agent PR Analysis",
    page_icon="🤖",
    layout="wide"
)

init_db()

# Initialize session state
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None
if 'repo_data' not in st.session_state:
    st.session_state.repo_data = None
if 'show_results' not in st.session_state:
    st.session_state.show_results = False

# ============================================
# HEADER
# ============================================

st.title("🤖 Multi-Agent GitHub Analysis")
st.markdown("""
Analyze repositories with 4 specialized AI agents:
- Code Architect - Deep technical analysis
- Tech Writer - Professional documentation
- Social Manager - Content creation
- Interview Coach - Interview questions + WhatsApp
""")

st.divider()

# ============================================
# INPUT SECTION
# ============================================

with st.sidebar:
    st.header("Setup")
    repo_url = st.text_input(
        "GitHub Repository URL",
        placeholder="https://github.com/owner/repo"
    )

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Analyze")
    
    if st.button("🚀 Analyze", type="primary", use_container_width=True):
        if not repo_url:
            st.error("Enter a GitHub URL")
        else:
            try:
                with st.spinner("Analyzing..."):
                    st.info("Fetching repo...")
                    repo_data = get_repo_details(repo_url)
                    st.session_state.repo_data = repo_data
                    
                    st.success(f"Processing {repo_data['name']}")
                    
                    st.info("Running 4 agents...")
                    result = run_crew(repo_data)
                    st.session_state.analysis_results = result
                    st.session_state.show_results = True
                    
                    st.success("Analysis completed!")
                    st.rerun()
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")

# ============================================
# RESULTS SECTION
# ============================================

if st.session_state.show_results and st.session_state.analysis_results:
    st.divider()
    st.subheader("Results")
    
    # Dropdown menu
    view_option = st.selectbox(
        "Select what to view:",
        [
            "Project Documentation",
            "README (Markdown)",
            "LinkedIn Post",
            "Interview Questions",
            "📊 Full Report"
        ],
        key="view_selector"
    )
    
    st.markdown("---")
    
    result_text = st.session_state.analysis_results
    repo_data = st.session_state.repo_data or {"name": "Unknown"}
    
    # ===== VIEW 1: PROJECT DOCUMENTATION =====
    if view_option == "Project Documentation":
        st.markdown("### Architecture & Documentation")
        
        arch_content = extract_section(result_text, "ARCHITECTURE ANALYSIS")
        
        if arch_content:
            st.markdown(arch_content)
        else:
            st.info("Architecture analysis not available. Showing full report preview.")
            st.markdown(result_text[:1500])
    
    # ===== VIEW 2: README =====
    elif view_option == "README (Markdown)":
        st.markdown("### Professional README")
        
        readme_content = extract_section(result_text, "README")
        
        if readme_content:
            st.markdown(readme_content)
        else:
            st.warning("README not found. Generating from analysis...")
            readme_content = generate_linkedin_post(result_text[:500])
            st.markdown(readme_content)
        
        # Download buttons
        st.divider()
        st.markdown("#### Download")
        
        col_md, col_txt = st.columns(2)
        
        download_data = readme_content if readme_content else "No README generated"
        
        with col_md:
            st.download_button(
                label="README.md",
                data=download_data,
                file_name=f"{repo_data.get('name', 'README')}.md",
                mime="text/markdown",
                use_container_width=True
            )
        
        with col_txt:
            st.download_button(
                label="README.txt",
                data=download_data,
                file_name=f"{repo_data.get('name', 'README')}.txt",
                mime="text/plain",
                use_container_width=True
            )
    
    # ===== VIEW 3: LINKEDIN POST =====
    elif view_option == "LinkedIn Post":
        st.markdown("### LinkedIn Post")
        
        linkedin_content = extract_section(result_text, "LINKEDIN POST")
        
        if linkedin_content:
            st.markdown(linkedin_content)
        else:
            st.info("Generating LinkedIn post...")
            linkedin_content = generate_linkedin_post(result_text[:500])
            st.markdown(linkedin_content)
        
        st.divider()
        
        if st.button("Copy to Clipboard", use_container_width=True):
            st.success("Copied! (Paste it in LinkedIn)")
    
    # ===== VIEW 4: INTERVIEW QUESTIONS =====
    elif view_option == "Interview Questions":
        st.markdown("### Technical Interview Questions")
        
        questions = extract_section(result_text, "INTERVIEW QUESTIONS")
        
        if questions:
            st.markdown(questions)
        else:
            st.info("Generating interview questions...")
            questions = generate_interview_questions(repo_data)
            st.markdown(questions)
        
        st.divider()
        st.markdown("#### Send via WhatsApp")
        
        col_phone, col_send = st.columns([3, 1])
        
        with col_phone:
            whatsapp_phone = st.text_input(
                "WhatsApp Number",
                placeholder="+1234567890",
                value=st.session_state.get("whatsapp_number", "")
            )
        
        with col_send:
            st.write("")
            if st.button("Send", use_container_width=True):
                if not whatsapp_phone:
                    st.error("Enter number")
                else:
                    st.session_state.whatsapp_number = whatsapp_phone
                    
                    with st.spinner("Sending..."):
                        success, msg = send_interview_questions(
                            questions.split("\n")[:5] if questions else [],
                            repo_data.get('name', 'Project'),
                            whatsapp_phone
                        )
                        
                        if success:
                            st.success(msg)
                        else:
                            st.error(msg)
    
    # ===== VIEW 5: FULL REPORT =====
    elif view_option == "📊 Full Report":
        st.markdown("### Complete Report")
        
        with st.expander("View Full Report", expanded=False):
            st.markdown(result_text)
    
    # ===== PROJECT INFO =====
    st.divider()
    st.markdown("### Project Info")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Repository", repo_data.get('name', 'Unknown')[:30])
    
    with col2:
        st.metric("Language", repo_data.get('language', 'Unknown'))
    
    with col3:
        files_count = len(repo_data.get('code', {})) if repo_data.get('code') else 0
        st.metric("Files", files_count)

# ============================================
# FOOTER
# ============================================

st.divider()
st.markdown("""
### Features

- 4 AI agents analyzing together
- Professional README generation
- LinkedIn content ready
- Technical interview questions
- WhatsApp integration
- Download-ready docs

**Powered by CrewAI + Groq + Streamlit + Twilio**
""")

