# 🚀 Deployment Guide - Messaging Report Analyzer

This guide provides step-by-step instructions for deploying the Messaging Report Analyzer on different platforms.

## 📋 Prerequisites

- Python 3.7 or higher
- Git (for version control)
- A GitHub account (for cloud deployment)

## 🏠 Local Development

### Quick Start

1. **Clone or download the project files**
2. **Navigate to the project directory:**
   ```bash
   cd messaging_report_analyzer
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser** and navigate to `http://localhost:8501`

### Testing

Run the test script to verify everything works:
```bash
python3 test_app.py
```

## ☁️ Cloud Deployment Options

### Option 1: Render.com (Recommended)

**Advantages:** Free tier, automatic deployments, easy setup

1. **Create a Render account** at [render.com](https://render.com)

2. **Create a new Web Service:**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository or upload files manually

3. **Configure the service:**
   - **Name:** `messaging-report-analyzer`
   - **Environment:** `Python`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
   - **Plan:** Free

4. **Deploy:** Click "Create Web Service"

5. **Access your app:** Your app will be available at `https://your-app-name.onrender.com`

### Option 2: Streamlit Cloud

**Advantages:** Native Streamlit support, automatic deployments

1. **Push your code to GitHub**

2. **Go to [share.streamlit.io](https://share.streamlit.io)**

3. **Sign in with GitHub**

4. **Deploy your app:**
   - Select your repository
   - Set the file path to `app.py`
   - Click "Deploy"

5. **Your app will be live** at `https://your-app-name.streamlit.app`

### Option 3: Heroku

**Advantages:** Mature platform, good documentation

1. **Install Heroku CLI**

2. **Create a `Procfile`:**
   ```
   web: streamlit run app.py --server.port $PORT --server.address 0.0.0.0
   ```

3. **Deploy:**
   ```bash
   heroku create your-app-name
   git add .
   git commit -m "Initial deployment"
   git push heroku main
   ```

### Option 4: Railway

**Advantages:** Simple deployment, good free tier

1. **Go to [railway.app](https://railway.app)**

2. **Connect your GitHub repository**

3. **Deploy automatically** - Railway will detect it's a Python app

## 🔧 Configuration

### Environment Variables

You can set these environment variables for customization:

- `STREAMLIT_SERVER_PORT`: Port number (default: 8501)
- `STREAMLIT_SERVER_ADDRESS`: Server address (default: 0.0.0.0)

### Custom Domain (Optional)

For production deployments, you can configure a custom domain:

1. **Render.com:** Go to your service → Settings → Custom Domains
2. **Streamlit Cloud:** Not supported for custom domains
3. **Heroku:** Use Heroku CLI or dashboard to add custom domain

## 📊 Monitoring & Analytics

### Built-in Streamlit Analytics

Streamlit Cloud provides basic analytics:
- Page views
- User sessions
- Geographic data

### Custom Analytics

You can add Google Analytics or other tracking:

1. **Add to your app.py:**
   ```python
   # Add this to the top of your app.py
   st.markdown("""
   <script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
   <script>
     window.dataLayer = window.dataLayer || [];
     function gtag(){dataLayer.push(arguments);}
     gtag('js', new Date());
     gtag('config', 'GA_MEASUREMENT_ID');
   </script>
   """, unsafe_allow_html=True)
   ```

## 🔒 Security Considerations

### File Upload Security

The app includes basic security measures:
- File type validation (only Excel/CSV)
- File size limits (Streamlit default)
- Input validation for required columns

### Additional Security (Production)

For production deployments, consider:

1. **Authentication:**
   ```python
   # Add to app.py
   import streamlit_authenticator as stauth
   
   # Configure authentication
   authenticator = stauth.Authenticate(
       names,
       usernames,
       hashed_passwords,
       'messaging_analyzer',
       'auth_key',
       cookie_expiry_days=30
   )
   ```

2. **Rate Limiting:**
   - Use a reverse proxy like Nginx
   - Implement API rate limiting

3. **HTTPS:** Most cloud platforms provide this automatically

## 🚨 Troubleshooting

### Common Issues

1. **Port already in use:**
   ```bash
   streamlit run app.py --server.port 8502
   ```

2. **Dependencies not found:**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

3. **File upload issues:**
   - Check file format (Excel/CSV only)
   - Verify required columns are present
   - Check file size (max 200MB for Streamlit)

4. **Deployment fails:**
   - Check build logs for errors
   - Verify all files are committed to Git
   - Ensure requirements.txt is up to date

### Getting Help

1. **Check the logs** in your deployment platform
2. **Test locally** first with `python3 test_app.py`
3. **Review the README.md** for detailed instructions
4. **Check Streamlit documentation** for app-specific issues

## 📈 Scaling

### Performance Optimization

1. **Caching:** Streamlit automatically caches functions with `@st.cache_data`
2. **Data processing:** Use pandas efficiently for large datasets
3. **Memory management:** Process data in chunks for very large files

### Scaling Options

1. **Render.com:** Upgrade to paid plan for more resources
2. **Streamlit Cloud:** Currently no scaling options
3. **Heroku:** Add dynos for more performance
4. **Railway:** Automatic scaling based on usage

## 🎯 Best Practices

1. **Version Control:** Always use Git for your code
2. **Testing:** Run tests before deployment
3. **Documentation:** Keep README and deployment guides updated
4. **Monitoring:** Set up alerts for your production app
5. **Backup:** Regular backups of your data and configuration

## 📞 Support

For deployment issues:
1. Check the platform-specific documentation
2. Review the troubleshooting section above
3. Check Streamlit community forums
4. Open an issue in the project repository

---

## 👨‍💻 Developer

**Subhadeep Mukherjee**  
*Data Analyst & Business Intelligence Developer*

This deployment guide was created to help users successfully deploy the Messaging Report Analyzer application across various platforms. 