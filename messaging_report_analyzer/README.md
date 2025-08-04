# 📊 Messaging Report Analyzer

A Streamlit application that analyzes messaging report data from Excel/CSV files and generates comprehensive summary tables for business intelligence and reporting.

## 🚀 Features

- **File Upload**: Accepts Excel (.xlsx, .xls) and CSV files
- **Data Validation**: Automatically checks for required columns
- **5 Summary Reports**: Generates detailed analysis tables
- **Excel Export**: Downloads individual reports or all reports as ZIP
- **Interactive UI**: Clean, modern interface with expandable sections
- **Real-time Analysis**: Instant processing and visualization

## 📋 Generated Reports

### 1. WABA Number Summary (`waba_summary.xlsx`)
- Groups data by WABA number
- Aggregates all count metrics (requested, submitted, sent, delivered, read, failed)
- Sorted by requested count (descending)

### 2. Template Name Summary (`template_summary.xlsx`)
- Groups data by template name
- Aggregates all count metrics
- Sorted by requested count (descending)

### 3. Pricing Model & Pricing Type Pivot (`pricingmodel_pricingtype_summary.xlsx`)
- Pivot table with pricing model and pricing type as rows
- Shows sent and delivered counts
- Useful for pricing analysis

### 4. Pricing Model & Origin Type Pivot (`pricingmodel_origintype_summary.xlsx`)
- Pivot table with pricing model and origin type as rows
- Shows sent and delivered counts
- Helps analyze origin-based performance

### 5. Account ID Summary (`account_summary.xlsx`)
- Groups data by account ID
- Aggregates all count metrics
- Sorted by requested count (descending)

## 📁 Required File Structure

Your input file must contain these columns:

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

## 🛠️ Installation & Setup

### Option 1: Local Development

1. **Clone or download the project files**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and navigate to `http://localhost:8501`

### Option 2: Deploy on Render.com

1. **Create a new Web Service** on Render.com
2. **Connect your GitHub repository** or upload the files
3. **Set the build command:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Set the start command:**
   ```bash
   streamlit run app.py --server.port $PORT --server.address 0.0.0.0
   ```
5. **Deploy** and access your application

### Option 3: Deploy on Streamlit Cloud

1. **Push your code to GitHub**
2. **Connect your repository** to Streamlit Cloud
3. **Deploy automatically** - Streamlit Cloud will detect the app and deploy it

## 📊 Usage

1. **Upload your file**: Use the file uploader to select your Excel or CSV file
2. **Wait for analysis**: The app will automatically process your data
3. **Review results**: Each summary table is displayed with key metrics
4. **Download reports**: Click the download buttons to get Excel files
5. **Get all reports**: Use the ZIP download to get all 5 reports at once

## 🎯 Sample Data

Here's an example of the expected data structure:

| wabanumber | tmplname | pricingmodel | pricingtype | origintype | accountid | requestedcount | submittedcount | sentcount | deliveredcount | readcount | failedcount |
|------------|----------|--------------|-------------|------------|-----------|----------------|----------------|-----------|----------------|-----------|-------------|
| WABA001    | Template1| Model1       | Type1       | Origin1    | ACC001    | 100            | 95             | 90        | 85             | 80        | 5           |
| WABA002    | Template2| Model2       | Type2       | Origin2    | ACC002    | 200            | 190            | 185       | 180            | 175       | 10          |

## 🔧 Dependencies

- `streamlit==1.28.1`: Web application framework
- `pandas==2.1.3`: Data manipulation and analysis
- `openpyxl==3.1.2`: Excel file reading
- `xlsxwriter==3.1.9`: Excel file writing
- `plotly==5.17.0`: Interactive visualizations

## 📈 Features in Detail

### Data Validation
- Automatically checks for required columns
- Provides clear error messages for missing data
- Validates file format (Excel/CSV)

### Interactive Tables
- Expandable sections for each report
- Key metrics displayed prominently
- Sortable and searchable data tables

### Export Options
- Individual Excel file downloads
- ZIP archive with all reports
- Auto-formatted Excel files with proper column widths

### Responsive Design
- Works on desktop and mobile devices
- Clean, modern UI with custom styling
- Intuitive navigation and user experience

## 🚀 Deployment Options

### Local Development
Perfect for testing and development:
```bash
streamlit run app.py
```

### Render.com
Great for production deployment with automatic scaling.

### Streamlit Cloud
Ideal for sharing and collaboration with automatic deployments.

### Heroku
Alternative cloud platform with easy deployment.

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.

## 📞 Support

For questions or support, please open an issue in the repository or contact the development team.

---

## 👨‍💻 Developer

**Subhadeep Mukherjee**  
*Data Analyst & Business Intelligence Developer*

This application was developed to provide comprehensive messaging report analysis capabilities for business intelligence and reporting needs. 