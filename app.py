import streamlit as st
import os
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from groq import Groq

# Load API key
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Page configuration
st.set_page_config(
    page_title="Academic Assistant", 
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for enhanced UI
st.markdown("""
<style>
    /* Modern gradient header */
    .main-title {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        animation: fadeIn 1s ease-in;
    }
    
    /* Card styling for better visual hierarchy */
    .stSelectbox, .stTextArea, .stTextInput {
        background: white;
        border-radius: 10px;
        padding: 5px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        transition: transform 0.3s ease;
    }
    
    .stSelectbox:hover, .stTextArea:hover, .stTextInput:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 20px rgba(102, 126, 234, 0.15);
    }
    
    /* Modern button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        font-weight: 600;
        letter-spacing: 0.5px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }
    
    /* Response container styling */
    .response-box {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 5px solid #667eea;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        margin: 1.5rem 0;
        animation: slideIn 0.5s ease;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #f8f9fa 0%, #ffffff 100%);
    }
    
    .sidebar-header {
        background: linear-gradient(135deg, #667eea20 0%, #764ba220 100%);
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        text-align: center;
    }
    
    /* Success message styling */
    .upload-success {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        padding: 1rem;
        border-radius: 10px;
        color: #155724;
        font-weight: 500;
        text-align: center;
        animation: pulse 2s infinite;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.02); }
        100% { transform: scale(1); }
    }
    
    /* Mode indicator */
    .mode-indicator {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 50px;
        font-size: 0.9rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    /* Difficulty level badges */
    .difficulty-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-left: 0.5rem;
    }
    
    .beginner { background: #e3f2fd; color: #1976d2; }
    .intermediate { background: #fff3e0; color: #f57c00; }
    .advanced { background: #fce4ec; color: #c2185b; }
    
    /* Loading spinner customization */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }
</style>
""", unsafe_allow_html=True)

# Enhanced title with animation
st.markdown("""
<div class="main-title">
    <h1>📚 Intelligent Academic Assistant</h1>
    <p style="font-size: 1.2rem; opacity: 0.9; margin-top: 0.5rem;">Powered by Llama 3 + Groq</p>
</div>
""", unsafe_allow_html=True)

# Sidebar with enhanced UI
with st.sidebar:
    st.markdown('<div class="sidebar-header">', unsafe_allow_html=True)
    st.markdown("### ⚙️ Configuration Panel")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Mode selection with icons
    mode = st.selectbox(
        "📌 Select Mode",
        ["Ask Question", "Summarize Text", "Explain Concept", "Upload Document"],
        help="Choose how you want to interact with the assistant"
    )
    
    st.markdown("---")
    
    # Difficulty selection with visual feedback
    st.markdown("### 🎯 Explanation Level")
    difficulty = st.selectbox(
        "Choose difficulty level:",
        ["Beginner", "Intermediate", "Advanced"],
        help="Select your preferred explanation depth"
    )
    
    # Visual indicator for selected difficulty
    difficulty_color = {
        "Beginner": "beginner",
        "Intermediate": "intermediate", 
        "Advanced": "advanced"
    }
    st.markdown(f"""
        <div style='text-align: center; margin-top: 0.5rem;'>
            <span class='difficulty-badge {difficulty_color[difficulty]}'>
                {difficulty} Level
            </span>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick tips section
    with st.expander("💡 Quick Tips"):
        st.markdown("""
        - Be specific with your questions
        - Upload PDFs for document Q&A
        - Adjust difficulty for better explanations
        - Responses are academic-focused
        """)

# LLM function (unchanged)
def ask_llm(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are an intelligent academic assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

# Main content area with enhanced containers
if mode == "Ask Question":
    st.markdown("### ❓ Ask Your Question")
    
    # Input container
    with st.container():
        question = st.text_area(
            "Enter your academic question below:",
            height=150,
            placeholder="e.g., Explain the theory of relativity, What is photosynthesis?, etc."
        )
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🔍 Get Answer", use_container_width=True):
                if question.strip():
                    with st.spinner("🤔 Processing your question..."):
                        prompt = f"Answer clearly and academically:\n{question}"
                        response = ask_llm(prompt)
                        
                        # Enhanced response display
                        st.markdown('<div class="response-box">', unsafe_allow_html=True)
                        st.markdown("#### 📋 Answer")
                        st.write(response)
                        st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.warning("⚠️ Please enter a question.")

elif mode == "Summarize Text":
    st.markdown("### 📝 Text Summarization")
    
    with st.container():
        text = st.text_area(
            "Paste your text here:",
            height=200,
            placeholder="Paste the article, paper, or text you want to summarize..."
        )
        
        if st.button("📊 Generate Summary", use_container_width=True):
            if text.strip():
                with st.spinner("📝 Creating summary..."):
                    prompt = f"Summarize this academically:\n{text}"
                    response = ask_llm(prompt)
                    
                    st.markdown('<div class="response-box">', unsafe_allow_html=True)
                    st.markdown("#### 📌 Summary")
                    st.write(response)
                    
                    # Simple stats
                    col1, col2 = st.columns(2)
                    with col1:
                        st.info(f"Original: {len(text.split())} words")
                    with col2:
                        st.info(f"Summary: {len(response.split())} words")
                    st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.warning("⚠️ Please paste some text to summarize.")

elif mode == "Explain Concept":
    st.markdown("### 💡 Concept Explanation")
    
    with st.container():
        concept = st.text_input(
            "Enter concept to explain:",
            placeholder="e.g., Quantum mechanics, Photosynthesis, etc."
        )
        
        if st.button("🎯 Explain Concept", use_container_width=True):
            if concept.strip():
                with st.spinner(f"Creating {difficulty.lower()} level explanation..."):
                    prompt = f"Explain {concept} for a {difficulty} level student."
                    response = ask_llm(prompt)
                    
                    st.markdown('<div class="response-box">', unsafe_allow_html=True)
                    st.markdown(f"#### 📚 {concept}")
                    st.write(response)
                    st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.warning("⚠️ Please enter a concept.")

elif mode == "Upload Document":
    st.markdown("### 📄 Document Q&A")
    
    with st.container():
        uploaded = st.file_uploader(
            "Upload a PDF file",
            type="pdf",
            help="Upload a PDF document to ask questions about its content"
        )

        if uploaded:
            with st.spinner("📖 Loading PDF..."):
                pdf = PdfReader(uploaded)
                text = ""
                for page in pdf.pages:
                    content = page.extract_text()
                    if content:
                        text += content
                
                # Enhanced success message
                st.markdown(f"""
                <div class="upload-success">
                    ✅ PDF loaded successfully!<br>
                    <small>Pages: {len(pdf.pages)} • Words: {len(text.split())}</small>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("---")
                
                question = st.text_input(
                    "Ask a question about the document:",
                    placeholder="e.g., What are the main points? Summarize chapter 1, etc."
                )

                if st.button("🔎 Ask from Document", use_container_width=True):
                    if question.strip():
                        with st.spinner("🔍 Analyzing document..."):
                            prompt = f"Based on this document:\n{text}\nAnswer:\n{question}"
                            response = ask_llm(prompt)
                            
                            st.markdown('<div class="response-box">', unsafe_allow_html=True)
                            st.markdown("#### 📋 Answer")
                            st.write(response)
                            st.markdown('</div>', unsafe_allow_html=True)
                    else:
                        st.warning("⚠️ Please enter a question.")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 1rem;'>
        <p>Made with ❤️ for students and educators</p>
    </div>
    """,
    unsafe_allow_html=True
)
