from dotenv import load_dotenv
load_dotenv()
import base64
import streamlit as st
import io
from PIL import Image 
import pdf2image
import google.generativeai as genai

# Configure the API key
genai.configure(api_key="AIzaSyBwAmIS9IZzJMTmGb9TnS_XbWrkFssdMyA")

def get_gemini_response(input_prompt, pdf_content, job_description):
    """Generates a response from the Gemini model."""
    model = genai.GenerativeModel('gemini-2.0-flash')
    response = model.generate_content([input_prompt, pdf_content[0], job_description])
    return response.text

def input_pdf_setup(uploaded_file):
    """Converts a PDF file to a base64-encoded image for processing."""
    if uploaded_file is not None:
        try:
            images = pdf2image.convert_from_bytes(uploaded_file.read(), poppler_path=r'C:\Users\omkar\Downloads\Release-24.08.0-0 (1)\poppler-24.08.0\Library\bin')
            first_page = images[0]
            img_byte_arr = io.BytesIO()
            first_page.save(img_byte_arr, format='JPEG')
            img_byte_arr = img_byte_arr.getvalue()
            pdf_parts = [{
                "mime_type": "image/jpeg",
                "data": base64.b64encode(img_byte_arr).decode()
            }]
            return pdf_parts
        except Exception as e:
            st.error(f"Error converting PDF: {e}. Ensure poppler is correctly installed and the path is valid.")
            return None
    else:
        st.warning("Please upload a PDF file.")
        return None

# --- Streamlit App Configuration ---
st.set_page_config(
    page_title="Resume ATS Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional Custom CSS (without white containers)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .main {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background-color: transparent;
    }
    
    /* Global styling */
    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Header styling */
    .main-header {
        text-align: center;
        padding: 2rem 0 3rem 0;
        border-bottom: 1px solid #e8ecef;
        margin-bottom: 2rem;
    }
    
    .main-header h1 {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        background-clip: text;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }
    
    .main-header p {
        font-size: 1.1rem;
        color: #64748b;
        font-weight: 400;
        margin-bottom: 0;
    }
    
    /* Button styling */
    .stButton > button {
        width: 100%;
        height: 3.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        font-size: 1.1rem;
        font-weight: 600;
        letter-spacing: 0.025em;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        margin-top: 1rem;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
        background: linear-gradient(135deg, #5a67d8 0%, #6b46c1 100%);
    }
    
    /* Remove white container backgrounds */
    .input-section {
        background: transparent;
        padding: 0;
        border: none;
        margin-bottom: 1rem;
        box-shadow: none;
    }
    
    /* Metric cards */
    .stMetric {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        margin-bottom: 1rem;
    }
    
    .stMetric > div > div:first-child {
        font-size: 0.9rem;
        font-weight: 500;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .stMetric > div > div:nth-child(2) {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1e293b;
    }
    
    /* Section headers */
    h2 {
        color: #ffffff;
        font-weight: 600;
        font-size: 1.5rem;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #e2e8f0;
    }
    
    h3 {
        color: #ffffff;
        font-weight: 600;
        font-size: 1.25rem;
        margin-bottom: 0.75rem;
    }
    
    /* File uploader */
    .stFileUploader > div {
        padding: 2rem;
        border: 2px dashed #cbd5e0;
        border-radius: 12px;
        text-align: center;
        background: transparent;
        transition: all 0.3s ease;
    }
    
    .stFileUploader > div:hover {
        border-color: #667eea;
        background: rgba(102, 126, 234, 0.05);
    }
    
    /* Text area */
    .stTextArea textarea {
        border-radius: 8px;
        border: 1px solid #cbd5e0;
        padding: 1rem;
        font-size: 0.95rem;
        line-height: 1.5;
        background: rgba(255, 255, 255, 0.1);
        color: #ffffff;
    }
    
    .stTextArea textarea::placeholder {
        color: #94a3b8;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #f1f5f9;
        border-radius: 12px;
        padding: 4px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        padding: 0px 24px;
        background-color: transparent;
        border-radius: 8px;
        color: #64748b;
        font-weight: 500;
        border: none;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: white;
        color: #667eea;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        font-weight: 600;
    }
    
    /* Sidebar */
    .css-1d391kg {
        background-color: #f8fafc;
    }
    
    /* Results section */
    .results-container {
        margin-top: 2rem;
        padding-top: 2rem;
        border-top: 1px solid #e2e8f0;
    }
    
    /* Warning and success messages */
    .stAlert {
        border-radius: 8px;
        border: none;
        padding: 1rem 1.25rem;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        font-weight: 600;
        font-size: 1rem;
        color: #334155;
    }
    
    /* Remove default padding */
    .block-container {
        padding-top: 1rem;
    }
    
    /* File uploader label styling */
    .stFileUploader label {
        color: #ffffff !important;
        font-weight: 500;
    }
    </style>
""", unsafe_allow_html=True)

# Professional Header (without image)
st.markdown("""
    <div class="main-header">
        <h1>Resume ATS Analyzer</h1>
        <p>Professional resume screening powered by advanced AI technology</p>
    </div>
""", unsafe_allow_html=True)

# Main input area (without white containers)
col1, col2 = st.columns([1.8, 1.2], gap="large")

with col1:
    st.markdown("### Job Description")
    input_text = st.text_area(
        label="",
        height=300,
        placeholder="Paste the complete job description here. Include all requirements, responsibilities, qualifications, and preferred skills...",
        help="The more detailed the job description, the more accurate the analysis will be."
    )

with col2:
    st.markdown("### Resume Upload")
    uploaded_files = st.file_uploader(
        label="",
        type=["pdf"],
        accept_multiple_files=True,
        help="Upload one or multiple PDF resumes for analysis"
    )
    
    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} resume(s) uploaded successfully")

# Analyze button
st.markdown('<div style="margin: 2rem 0;">', unsafe_allow_html=True)
run_button = st.button("🎯 Analyze Resumes", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# Analysis results
if run_button:
    if not input_text.strip():
        st.warning("⚠️ Please provide a job description to begin the analysis.")
    elif not uploaded_files:
        st.warning("⚠️ Please upload at least one PDF resume.")
    else:
        st.markdown('<div class="results-container">', unsafe_allow_html=True)
        st.markdown("## 📊 Analysis Results")
        
        # Analysis prompt
        match_prompt = """
        You are a skilled ATS (Applicant Tracking System) with a deep understanding of tech roles, software engineering, and data science. Your task is to analyze the uploaded resume against the provided job description.

        Calculate the EXACT percentage match based on the following criteria:

        SCORING METHOD:
        1. Extract ALL key requirements from the job description (e.g., specific skills, qualifications, years of experience, project types).
        2. Check the resume for each requirement. Look for evidence in the skills section, project descriptions, and work experience.
        3. Weighting:
           - Must-have requirements (e.g., 5+ years of experience, specific certifications): 25%
           - Technical skills (e.g., Python, SQL, AWS, Docker): 50%
           - Experience years/roles (e.g., "managed a team," "led a project"): 25%

        OUTPUT FORMAT:
        Please provide a structured response using markdown, starting with the final percentage, followed by a detailed breakdown.

        **Match Percentage**: XX% (a single, exact number)
        
        **Key Matches**:
        - [✓] Requirement 1 (e.g., "5 years of Python experience" is a match)
        - [✓] Requirement 2 (e.g., "Experience with AWS" is present in projects)
        
        **Key Misses**:
        - [✗] Missing Requirement 1 (e.g., "No mention of TensorFlow experience")
        - [✗] Missing Requirement 2 (e.g., "Lacks experience in CI/CD pipelines")
        
        **Suggestions for Improvement**:
        - Add or elaborate on [specific missing skill].
        - Quantify achievements more (e.g., "increased performance by 20%").
        - Highlight [specific experience] more clearly to align with the JD.
        """
        
        with st.spinner("🔄 Analyzing resumes with advanced AI..."):
            tabs = st.tabs([f"Resume {i+1}" for i in range(len(uploaded_files))])
            
            for i, uploaded_file in enumerate(uploaded_files):
                with tabs[i]:
                    try:
                        pdf_content = input_pdf_setup(uploaded_file)
                        if pdf_content:
                            response = get_gemini_response(match_prompt, pdf_content, input_text)
                            
                            # Extract and display score
                            if "**Match Percentage**:" in response:
                                try:
                                    perc_str = response.split("**Match Percentage**:")[1].split("%")[0].strip()
                                    perc = float(perc_str)
                                    
                                    # Display metric with color coding
                                    if perc >= 80:
                                        delta_color = "normal"
                                        status = "Excellent Match"
                                    elif perc >= 60:
                                        delta_color = "normal" 
                                        status = "Good Match"
                                    else:
                                        delta_color = "inverse"
                                        status = "Needs Improvement"
                                    
                                    st.metric(
                                        label="ATS Compatibility Score",
                                        value=f"{perc:.0f}%",
                                        delta=status,
                                        delta_color=delta_color
                                    )
                                except (ValueError, IndexError):
                                    st.warning("Could not parse match percentage from analysis.")
                            
                            st.divider()
                            
                            # Display detailed analysis
                            with st.expander("📋 Detailed Analysis & Recommendations", expanded=True):
                                st.markdown(response)
                                
                        else:
                            st.error("❌ Could not process the PDF file. Please check the file format and try again.")
                            
                    except Exception as e:
                        st.error(f"❌ Error analyzing resume {i+1}: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)

# Enhanced Sidebar
with st.sidebar:
    st.markdown("### 🚀 How It Works")
    st.markdown("""
    **Step 1:** Input Job Description  
    Paste the complete job posting including requirements and qualifications.
    
    **Step 2:** Upload Resume(s)  
    Upload one or multiple PDF resumes for comparison.
    
    **Step 3:** Get AI Analysis  
    Receive detailed scoring and improvement recommendations.
    """)
    
    st.markdown("---")
    
    st.markdown("### 💡 Optimization Tips")
    with st.expander("Best Practices", expanded=False):
        st.markdown("""
        **Keyword Optimization:**
        - Use exact terms from job descriptions
        - Include industry-specific terminology
        - Match technical skill names precisely
        
        **Quantifiable Results:**
        - Add metrics to achievements
        - Use percentages and numbers
        - Highlight measurable impact
        
        **ATS-Friendly Format:**
        - Use standard section headers
        - Avoid complex formatting
        - Include relevant keywords naturally
        """)
    
    st.markdown("---")
    st.caption("Built with ❤️ by Omkar Katore")
