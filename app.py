# pyrefly: ignore [missing-import]
# pyrefly: ignore [import-error]
import streamlit as st
import pandas as pd
# pyrefly: ignore [missing-import]
import numpy as np
import os
# pyrefly: ignore [missing-import]
import matplotlib.pyplot as plt
from analyzer import StudentPerformanceAnalyzer
from data_generator import generate_sample_data

# Set page config
st.set_page_config(
    page_title="Student Performance Analyzer",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium UI CSS injection
st.markdown("""
<style>
    .main-title {
        font-family: 'Outfit', 'Inter', sans-serif;
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(135deg, #4A69BD 0%, #079992 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .sub-title {
        font-family: 'Inter', sans-serif;
        font-size: 1.1rem;
        color: #7A8B9E;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #F8F9FA;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.02);
        border: 1px solid #E1E8ED;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.04);
        border-color: #4A69BD;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #2C3E50;
    }
    .metric-label {
        font-size: 0.9rem;
        color: #7F8C8D;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
</style>
""", unsafe_allow_html=True)

# Application Heading
st.markdown('<div class="main-title">🎓 Student Performance Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Interactive descriptive analytics & visual insights dashboard</div>', unsafe_allow_html=True)

# ----------------- DATA LOADING -----------------
# Sidebar options
st.sidebar.markdown("### ⚙️ Dashboard Controls")

# CSV Selection / Upload
uploaded_file = st.sidebar.file_uploader("Upload Student Scores CSV", type=["csv"])

# Define file paths
default_csv = "student_scores.csv"

# Fallback dataset generation
if not os.path.exists(default_csv) and uploaded_file is None:
    st.sidebar.warning("No default dataset found.")
    if st.sidebar.button("Generate Default Student CSV"):
        generate_sample_data(default_csv, 50)
        st.rerun()

# Determine dataset path
data_source = None
if uploaded_file is not None:
    # Save uploaded file temporarily to pass to the analyzer
    temp_path = "uploaded_scores.csv"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    data_source = temp_path
else:
    if os.path.exists(default_csv):
        data_source = default_csv

# Passing score threshold
passing_score = st.sidebar.slider("Passing Grade Threshold (%)", min_value=30, max_value=80, value=40, step=5)

if data_source:
    try:
        # Load and analyze data
        analyzer = StudentPerformanceAnalyzer(data_source)
        
        # Quick summary to show in sidebar
        summary = analyzer.get_overall_summary(passing_score)
        
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 📊 Live Class Summary")
        st.sidebar.metric("Total Students", f"{summary.get('total_students')}")
        st.sidebar.metric("Class Average", f"{summary.get('class_average')}%")
        st.sidebar.metric("Passing Rate", f"{summary.get('pass_percentage')}%")
        
        # ----------------- TABS SETUP -----------------
        tab_overview, tab_subjects, tab_plots, tab_explorer, tab_clean_log = st.tabs([
            "📊 Overview Dashboard",
            "📚 Subject Analytics",
            "📈 Visualizations",
            "🔍 Data Explorer",
            "🧹 Data Cleaning Log"
        ])
        
        # ----------------- OVERVIEW TAB -----------------
        with tab_overview:
            st.subheader("Key Academic Indicators")
            
            # Metric Columns
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{summary.get('total_students')}</div>
                    <div class="metric-label">Total Students</div>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{summary.get('class_average')}%</div>
                    <div class="metric-label">Class Average</div>
                </div>
                """, unsafe_allow_html=True)
            with col3:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value" style="color: {'#27ae60' if summary.get('pass_percentage') >= 70 else '#e67e22'}">{summary.get('pass_percentage')}%</div>
                    <div class="metric-label">Pass Percentage</div>
                </div>
                """, unsafe_allow_html=True)
            with col4:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value" style="font-size: 1.4rem; padding-top: 0.5rem; text-overflow: ellipsis; overflow: hidden; white-space: nowrap;">{summary.get('best_subject')}</div>
                    <div class="metric-label">Best Subject</div>
                </div>
                """, unsafe_allow_html=True)
                
            st.markdown("---")
            
            # Top Performers List
            st.subheader("⭐ Top 5 Performers")
            top_performers = analyzer.get_top_performers(5)
            st.dataframe(top_performers, use_container_width=True)
            
        # ----------------- SUBJECTS TAB -----------------
        with tab_subjects:
            st.subheader("Subject-wise Performance Breakdown")
            subj_stats = analyzer.get_subject_statistics()
            st.dataframe(subj_stats, use_container_width=True)
            
            st.markdown("---")
            
            # Struggling students section
            st.subheader("⚠️ Academic Support Alerts")
            st.markdown(f"Students performing below target criteria (Average score **< {passing_score}%** or failing individual subjects):")
            strugglers = analyzer.get_struggling_students(passing_score)
            if len(strugglers) == 0:
                st.success(f"Excellent! All students are meeting the passing score threshold of {passing_score}% across all subjects.")
            else:
                st.dataframe(strugglers, use_container_width=True)
                
        # ----------------- VISUALIZATIONS TAB -----------------
        with tab_plots:
            st.subheader("Performance Distribution & Comparisons")
            
            # Display plots in a 2x2 grid
            col_left, col_right = st.columns(2)
            
            with col_left:
                st.markdown("#### Subject Comparison")
                fig1 = analyzer.get_subject_comparison_fig()
                st.pyplot(fig1)
                
                st.markdown("#### Performance Density Spread")
                fig3 = analyzer.get_performance_spread_fig()
                st.pyplot(fig3)
                
            with col_right:
                st.markdown("#### Score Range Distributions")
                fig2 = analyzer.get_score_distribution_fig()
                st.pyplot(fig2)
                
                st.markdown("#### Top Performers Subject Contribution")
                fig4 = analyzer.get_top_performers_fig()
                st.pyplot(fig4)
                
        # ----------------- DATA EXPLORER TAB -----------------
        with tab_explorer:
            st.subheader("Cleaned Dataset Explorer")
            
            # Search Bar
            search_query = st.text_input("🔍 Search Student Name:")
            
            # Filters
            subjects_filter = st.multiselect("Select Subjects to View", options=analyzer.subjects, default=analyzer.subjects)
            display_cols = ['Student_ID', 'Name'] + subjects_filter + ['Total_Score', 'Average_Score']
            
            filtered_df = analyzer.df
            if search_query:
                filtered_df = filtered_df[filtered_df['Name'].str.contains(search_query, case=False)]
                
            st.dataframe(filtered_df[display_cols], use_container_width=True)
            
            # CSV Download
            csv_data = filtered_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Cleaned CSV Dataset",
                data=csv_data,
                file_name="cleaned_student_performance.csv",
                mime="text/csv"
            )
            
        # ----------------- CLEANING LOG TAB -----------------
        with tab_clean_log:
            st.subheader("Data Cleaning Log")
            st.markdown("Any missing marks (`NaN`) detected during data ingestion have been automatically replaced by their corresponding subject's mean score to maintain accurate class representation. Log details are listed below:")
            
            if len(analyzer.imputation_log) == 0:
                st.info("Perfect! No missing scores or NaNs were found in the uploaded file.")
            else:
                log_df = pd.DataFrame(analyzer.imputation_log)
                st.table(log_df)
                
    except Exception as e:
        st.error(f"Error loading student dataset: {e}")
        st.info("Please verify the structure and columns of the CSV file. Required columns include 'Student_ID' (optional), 'Name', and numeric subject score columns.")
else:
    st.info("Please load or generate a student dataset to begin.")
