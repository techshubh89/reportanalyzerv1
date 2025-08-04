import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO
import base64
import os
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Messaging Report Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 2rem;
        margin-bottom: 1rem;
        padding: 0.5rem;
        background-color: #ecf0f1;
        border-radius: 5px;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 0.5rem 0;
    }
    .download-button {
        background-color: #28a745;
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        text-decoration: none;
        display: inline-block;
        margin: 0.5rem 0;
    }
    .download-button:hover {
        background-color: #218838;
        color: white;
        text-decoration: none;
    }
</style>
""", unsafe_allow_html=True)

def create_download_link(df, filename, text):
    """Create a download link for a DataFrame as Excel file"""
    output = BytesIO()
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df.to_excel(writer, sheet_name='Summary', index=True)
        # Auto-adjust columns width
        worksheet = writer.sheets['Summary']
        for i, col in enumerate(df.columns):
            max_len = max(df[col].astype(str).apply(len).max(), len(col)) + 2
            worksheet.set_column(i + 1, i + 1, max_len)
    
    b64 = base64.b64encode(output.getvalue()).decode()
    href = f'<a href="data:application/vnd.openxmlformats-officedocument.spreadsheetml.sheet;base64,{b64}" download="{filename}" class="download-button">{text}</a>'
    return href

def analyze_messaging_data(df):
    """Analyze the messaging data and return all summary tables"""
    
    # Define the columns to aggregate
    count_columns = ['requestedcount', 'submittedcount', 'sentcount', 'deliveredcount', 'readcount', 'failedcount']
    
    # 1. WABA Number Summary
    waba_summary = df.groupby('wabanumber')[count_columns].sum().reset_index()
    waba_summary = waba_summary.sort_values('requestedcount', ascending=False)
    
    # 2. Template Name Summary
    template_summary = df.groupby('tmplname')[count_columns].sum().reset_index()
    template_summary = template_summary.sort_values('requestedcount', ascending=False)
    
    # 3. Pricing Model & Pricing Type Pivot
    pricing_model_type_pivot = df.pivot_table(
        values=['sentcount', 'deliveredcount'],
        index=['pricingmodel', 'pricingtype'],
        aggfunc='sum',
        fill_value=0
    ).reset_index()
    
    # 4. Pricing Model & Origin Type Pivot
    pricing_model_origin_pivot = df.pivot_table(
        values=['sentcount', 'deliveredcount'],
        index=['pricingmodel', 'origintype'],
        aggfunc='sum',
        fill_value=0
    ).reset_index()
    
    # 5. Account ID Summary
    account_summary = df.groupby('accountid')[count_columns].sum().reset_index()
    account_summary = account_summary.sort_values('requestedcount', ascending=False)
    
    return {
        'waba_summary': waba_summary,
        'template_summary': template_summary,
        'pricing_model_type_pivot': pricing_model_type_pivot,
        'pricing_model_origin_pivot': pricing_model_origin_pivot,
        'account_summary': account_summary
    }

def display_summary_section(title, df, filename, description):
    """Display a summary section with expandable details and download link"""
    
    st.markdown(f"<h3 class='section-header'>{title}</h3>", unsafe_allow_html=True)
    st.markdown(f"<p>{description}</p>", unsafe_allow_html=True)
    
    # Display key metrics
    col1, col2, col3 = st.columns(3)
    
    if 'requestedcount' in df.columns:
        with col1:
            st.metric("Total Requested", f"{df['requestedcount'].sum():,}")
        with col2:
            st.metric("Total Sent", f"{df['sentcount'].sum():,}")
        with col3:
            st.metric("Total Delivered", f"{df['deliveredcount'].sum():,}")
    
    # Display the table in an expandable section
    with st.expander(f"📋 View {title} Table", expanded=False):
        st.dataframe(df, use_container_width=True)
    
    # Download link
    st.markdown(create_download_link(df, filename, f"📥 Download {filename}"), unsafe_allow_html=True)
    st.markdown("---")

def main():
    # Header
    st.markdown('<h1 class="main-header">📊 Messaging Report Analyzer</h1>', unsafe_allow_html=True)
    
    # File upload section
    st.markdown("### 📁 Upload Your Messaging Report")
    st.markdown("Upload an Excel (.xlsx) or CSV file containing your messaging report data.")
    
    uploaded_file = st.file_uploader(
        "Choose a file",
        type=['xlsx', 'xls', 'csv'],
        help="Upload your messaging report file (Excel or CSV format)"
    )
    
    if uploaded_file is not None:
        try:
            # Read the file
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(upload_file=uploaded_file)
            
            # Display file info
            st.success(f"✅ File uploaded successfully: {uploaded_file.name}")
            st.info(f"📊 Data shape: {df.shape[0]} rows × {df.shape[1]} columns")
            
            # Check required columns
            required_columns = ['wabanumber', 'tmplname', 'pricingmodel', 'pricingtype', 
                              'origintype', 'accountid', 'requestedcount', 'submittedcount', 
                              'sentcount', 'deliveredcount', 'readcount', 'failedcount']
            
            missing_columns = [col for col in required_columns if col not in df.columns]
            
            if missing_columns:
                st.error(f"❌ Missing required columns: {', '.join(missing_columns)}")
                st.info("Please ensure your file contains all required columns.")
                return
            
            # Analyze the data
            with st.spinner("🔄 Analyzing data and generating summaries..."):
                summaries = analyze_messaging_data(df)
            
            st.success("✅ Analysis complete! Generated 5 summary reports.")
            
            # Display all summaries
            st.markdown("## 📈 Generated Summary Reports")
            
            # 1. WABA Number Summary
            display_summary_section(
                "1. WABA Number Summary",
                summaries['waba_summary'],
                "waba_summary.xlsx",
                "Summary grouped by WABA number with aggregated counts for all messaging metrics."
            )
            
            # 2. Template Name Summary
            display_summary_section(
                "2. Template Name Summary",
                summaries['template_summary'],
                "template_summary.xlsx",
                "Summary grouped by template name, sorted by requested count (descending)."
            )
            
            # 3. Pricing Model & Pricing Type Pivot
            display_summary_section(
                "3. Pricing Model & Pricing Type Pivot",
                summaries['pricing_model_type_pivot'],
                "pricingmodel_pricingtype_summary.xlsx",
                "Pivot table showing sent and delivered counts by pricing model and pricing type."
            )
            
            # 4. Pricing Model & Origin Type Pivot
            display_summary_section(
                "4. Pricing Model & Origin Type Pivot",
                summaries['pricing_model_origin_pivot'],
                "pricingmodel_origintype_summary.xlsx",
                "Pivot table showing sent and delivered counts by pricing model and origin type."
            )
            
            # 5. Account ID Summary
            display_summary_section(
                "5. Account ID Summary",
                summaries['account_summary'],
                "account_summary.xlsx",
                "Summary grouped by account ID with aggregated counts for all messaging metrics."
            )
            
            # Download all files section
            st.markdown("## 📦 Download All Reports")
            st.markdown("Download all 5 Excel files as a single ZIP archive:")
            
            # Create a ZIP file with all reports
            import zipfile
            from io import BytesIO
            
            zip_buffer = BytesIO()
            with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
                # Add each summary to the ZIP
                files_to_add = [
                    (summaries['waba_summary'], 'waba_summary.xlsx'),
                    (summaries['template_summary'], 'template_summary.xlsx'),
                    (summaries['pricing_model_type_pivot'], 'pricingmodel_pricingtype_summary.xlsx'),
                    (summaries['pricing_model_origin_pivot'], 'pricingmodel_origintype_summary.xlsx'),
                    (summaries['account_summary'], 'account_summary.xlsx')
                ]
                
                for df, filename in files_to_add:
                    output = BytesIO()
                    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
                        df.to_excel(writer, sheet_name='Summary', index=False)
                        # Auto-adjust columns width
                        worksheet = writer.sheets['Summary']
                        for i, col in enumerate(df.columns):
                            max_len = max(df[col].astype(str).apply(len).max(), len(col)) + 2
                            worksheet.set_column(i, i, max_len)
                    
                    zip_file.writestr(filename, output.getvalue())
            
            # Create download link for ZIP
            b64_zip = base64.b64encode(zip_buffer.getvalue()).decode()
            zip_download_link = f'<a href="data:application/zip;base64,{b64_zip}" download="messaging_reports_{datetime.now().strftime("%Y%m%d_%H%M%S")}.zip" class="download-button">📦 Download All Reports (ZIP)</a>'
            st.markdown(zip_download_link, unsafe_allow_html=True)
            
        except Exception as e:
            st.error(f"❌ Error processing file: {str(e)}")
            st.info("Please ensure your file is in the correct format and contains the required columns.")
    
    else:
        # Show sample data structure
        st.markdown("### 📋 Expected File Structure")
        st.markdown("""
        Your file should contain the following columns:
        
        **Required Columns:**
        - `wabanumber`: WABA number identifier
        - `tmplname`: Template name
        - `pricingmodel`: Pricing model
        - `pricingtype`: Pricing type
        - `origintype`: Origin type
        - `accountid`: Account ID
        
        **Count Columns:**
        - `requestedcount`: Number of requested messages
        - `submittedcount`: Number of submitted messages
        - `sentcount`: Number of sent messages
        - `deliveredcount`: Number of delivered messages
        - `readcount`: Number of read messages
        - `failedcount`: Number of failed messages
        """)
        
        # Sample data
        st.markdown("### 📝 Sample Data Structure")
        sample_data = pd.DataFrame({
            'wabanumber': ['WABA001', 'WABA002', 'WABA001'],
            'tmplname': ['Template1', 'Template2', 'Template1'],
            'pricingmodel': ['Model1', 'Model2', 'Model1'],
            'pricingtype': ['Type1', 'Type2', 'Type1'],
            'origintype': ['Origin1', 'Origin2', 'Origin1'],
            'accountid': ['ACC001', 'ACC002', 'ACC001'],
            'requestedcount': [100, 200, 150],
            'submittedcount': [95, 190, 145],
            'sentcount': [90, 185, 140],
            'deliveredcount': [85, 180, 135],
            'readcount': [80, 175, 130],
            'failedcount': [5, 10, 5]
        })
        st.dataframe(sample_data, use_container_width=True)
    
    # Footer with signature
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 20px; background-color: #f8f9fa; border-radius: 10px; margin-top: 30px;">
        <p style="color: #6c757d; font-size: 14px; margin: 0;">
            📊 <strong>Messaging Report Analyzer</strong><br>
            Developed by <strong>Subhadeep Mukherjee</strong><br>
            <em>Data Analysis & Business Intelligence Solution</em>
        </p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main() 