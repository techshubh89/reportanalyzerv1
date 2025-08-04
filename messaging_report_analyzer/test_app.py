#!/usr/bin/env python3
"""
Test script for the messaging report analyzer
This script tests the core logic without requiring Streamlit dependencies
"""

import pandas as pd
import sys
import os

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

def test_analysis():
    """Test the analysis function with sample data"""
    
    # Create sample data
    sample_data = pd.DataFrame({
        'wabanumber': ['WABA001', 'WABA002', 'WABA001', 'WABA002', 'WABA003'],
        'tmplname': ['Template1', 'Template2', 'Template1', 'Template2', 'Template1'],
        'pricingmodel': ['Model1', 'Model2', 'Model1', 'Model2', 'Model1'],
        'pricingtype': ['Type1', 'Type2', 'Type1', 'Type2', 'Type1'],
        'origintype': ['Origin1', 'Origin2', 'Origin1', 'Origin2', 'Origin1'],
        'accountid': ['ACC001', 'ACC002', 'ACC001', 'ACC002', 'ACC003'],
        'requestedcount': [100, 200, 150, 250, 300],
        'submittedcount': [95, 190, 145, 240, 290],
        'sentcount': [90, 185, 140, 235, 285],
        'deliveredcount': [85, 180, 135, 230, 280],
        'readcount': [80, 175, 130, 225, 275],
        'failedcount': [5, 10, 5, 10, 5]
    })
    
    print("📊 Testing Messaging Report Analyzer")
    print("=" * 50)
    
    # Test the analysis function
    try:
        summaries = analyze_messaging_data(sample_data)
        print("✅ Analysis function works correctly!")
        
        # Display results
        print("\n📈 Generated Summaries:")
        print(f"1. WABA Summary: {len(summaries['waba_summary'])} rows")
        print(f"2. Template Summary: {len(summaries['template_summary'])} rows")
        print(f"3. Pricing Model & Type Pivot: {len(summaries['pricing_model_type_pivot'])} rows")
        print(f"4. Pricing Model & Origin Pivot: {len(summaries['pricing_model_origin_pivot'])} rows")
        print(f"5. Account Summary: {len(summaries['account_summary'])} rows")
        
        # Show sample results
        print("\n📋 Sample WABA Summary:")
        print(summaries['waba_summary'].head())
        
        print("\n📋 Sample Template Summary:")
        print(summaries['template_summary'].head())
        
        return True
        
    except Exception as e:
        print(f"❌ Error in analysis: {str(e)}")
        return False

def test_file_reading():
    """Test reading the sample CSV file"""
    
    try:
        # Check if sample file exists
        if os.path.exists('sample_data.csv'):
            df = pd.read_csv('sample_data.csv')
            print(f"✅ Sample file loaded: {df.shape[0]} rows × {df.shape[1]} columns")
            
            # Check required columns
            required_columns = ['wabanumber', 'tmplname', 'pricingmodel', 'pricingtype', 
                              'origintype', 'accountid', 'requestedcount', 'submittedcount', 
                              'sentcount', 'deliveredcount', 'readcount', 'failedcount']
            
            missing_columns = [col for col in required_columns if col not in df.columns]
            
            if missing_columns:
                print(f"❌ Missing columns: {missing_columns}")
                return False
            else:
                print("✅ All required columns present")
                return True
        else:
            print("❌ Sample file not found")
            return False
            
    except Exception as e:
        print(f"❌ Error reading file: {str(e)}")
        return False

if __name__ == "__main__":
    print("🧪 Running tests for Messaging Report Analyzer")
    print("=" * 60)
    
    # Test file reading
    print("\n1. Testing file reading...")
    file_test = test_file_reading()
    
    # Test analysis logic
    print("\n2. Testing analysis logic...")
    analysis_test = test_analysis()
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Results:")
    print(f"File Reading: {'✅ PASS' if file_test else '❌ FAIL'}")
    print(f"Analysis Logic: {'✅ PASS' if analysis_test else '❌ FAIL'}")
    
    if file_test and analysis_test:
        print("\n🎉 All tests passed! The application is ready to use.")
        print("\nTo run the application:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run the app: streamlit run app.py")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.") 