import streamlit as st
import pandas as pd
import plotly.express as px
from task1.chatbot import ChatBot
from datetime import datetime
import os
from task1.config import *
from typing import Optional
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="BMW Tasks Dashboard", layout="wide")

# Initialize session state
if 'chatbot' not in st.session_state:
    st.session_state.chatbot = ChatBot()
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'similarity_model' not in st.session_state:
    st.session_state.similarity_model = None

def load_and_process_tables(file1, file2):
    """Task 2: Binary Classification preprocessing"""
    try:
        # Reset file pointers
        file1.seek(0)
        file2.seek(0)
        
        # Load CSV files with correct parameters
        df1 = pd.read_csv(file1, 
                         sep=';',  # Use semicolon separator
                         encoding='utf-8',  # UTF-8 encoding
                         header=0,  # First row as header
                         skipinitialspace=True)  # Skip spaces after separator
        st.write("Successfully loaded Table 1")
        
        # Reset file2 again just to be safe
        file2.seek(0)
        df2 = pd.read_csv(file2, 
                         sep=';',
                         encoding='utf-8',
                         header=0,
                         skipinitialspace=True)
        st.write("Successfully loaded Table 2")
        
        # Debug information
        st.write("Table 1 shape:", df1.shape)
        st.write("Table 2 shape:", df2.shape)
        
        # Clean column names
        df1.columns = df1.columns.str.strip()
        df2.columns = df2.columns.str.strip()
        
        st.write("Table 1 columns:", df1.columns.tolist())
        st.write("Table 2 columns:", df2.columns.tolist())
        
        # Merge on 'ID' column
        merged_df = pd.merge(df1, df2, on='ID', how='inner')
        st.write(f"Merged data shape: {merged_df.shape}")
        
        # Clean 'Type' column if exists
        if 'Type' in merged_df.columns:
            merged_df['Type'] = merged_df['Type'].str.strip()
        
        return merged_df
        
    except Exception as e:
        st.error(f"Error processing tables: {str(e)}")
        # Try to show file contents for debugging
        try:
            file1.seek(0)
            file2.seek(0)
            st.write("Table 1 content (first few lines):")
            st.code(file1.read().decode('utf-8')[:500])
            st.write("Table 2 content (first few lines):")
            st.code(file2.read().decode('utf-8')[:500])
        except Exception as debug_e:
            st.error(f"Error showing debug info: {str(debug_e)}")
        return None

def find_similar_parts(df, description_col='DESCRIPTION', top_n=5):
    """Task 3: Parts similarity analysis using TF-IDF"""
    try:
        # Clean descriptions
        descriptions = df[description_col].astype(str).str.strip()
        
        # Use TF-IDF
        vectorizer = TfidfVectorizer(stop_words='english')
        tfidf_matrix = vectorizer.fit_transform(descriptions)
        similarity_matrix = cosine_similarity(tfidf_matrix)
        
        similar_parts = {}
        for idx in range(len(df)):
            sim_scores = list(enumerate(similarity_matrix[idx]))
            sim_scores = sorted([(i, score) for i, score in sim_scores if i != idx], 
                              key=lambda x: x[1], reverse=True)
            top_similar = sim_scores[:top_n]
            similar_parts[df.index[idx]] = [
                {
                    'part_id': df.index[i],
                    'description': df.iloc[i][description_col],
                    'similarity': score
                } for i, score in top_similar
            ]
        return similar_parts
        
    except Exception as e:
        st.error(f"Error in similarity analysis: {str(e)}")
        st.write("DataFrame info:")
        st.write(df.info())
        return None

def calculate_hours(ts1: str, ts2: str, business_hours: bool = False) -> float:
    """Task 4 & 5: Calculate hour difference"""
    try:
        dt1 = datetime.strptime(ts1, "%Y/%m/%d %H:%M")
        dt2 = datetime.strptime(ts2, "%Y/%m/%d %H:%M")
        
        if business_hours:
            # Count only 09:00-17:00 on weekdays
            total_hours = 0
            current = dt1
            while current < dt2:
                if current.weekday() < 5:  # Monday to Friday
                    if 9 <= current.hour < 17:
                        total_hours += 1
                current = current + pd.Timedelta(hours=1)
            return total_hours
        else:
            # Simple hour difference
            diff = dt2 - dt1
            return round(diff.total_seconds() / 3600)
    except ValueError as e:
        st.error(f"Invalid date format: {e}")
        return 0

def main():
    st.title("BMW Technical Assessment Dashboard")
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Task 1: Chatbot",
        "Task 2: Classification",
        "Task 3: Parts Similarity",
        "Task 4: Timestamp",
        "Task 5: Business Hours"
    ])
    
    with tab1:
        st.header("Task 1: LLM Chatbot")
        user_input = st.text_input("You:", key="user_input")
        
        if st.button("Send"):
            if user_input:
                st.session_state.chat_history.append({"role": "user", "content": user_input})
                response = st.session_state.chatbot.generate_response(user_input)
                if response:
                    st.session_state.chat_history.append({"role": "assistant", "content": response})
        
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                st.write(f"You: {message['content']}")
            else:
                st.write(f"Assistant: {message['content']}")
    
    with tab2:
        st.header("Task 2: Binary Classification")
        
        st.info("""
        The tables will be merged on the 'ID' column.
        Table 2 should contain a 'Type' column for classification.
        """)
        
        col1, col2 = st.columns(2)
        with col1:
            file1 = st.file_uploader("Upload table_1.csv", type=['csv'])
            if file1:
                try:
                    # Reset file pointer
                    file1.seek(0)
                    df1 = pd.read_csv(file1, sep=';', encoding='utf-8')
                    st.write("Table 1 Preview:")
                    st.dataframe(df1.head())
                    st.write(f"Number of rows: {len(df1)}")
                    st.write("Columns:", df1.columns.tolist())
                except Exception as e:
                    st.error(f"Error reading Table 1: {str(e)}")
                    try:
                        file1.seek(0)
                        st.code(file1.read().decode('utf-8')[:500])
                    except:
                        pass
        
        with col2:
            file2 = st.file_uploader("Upload table_2.csv", type=['csv'])
            if file2:
                try:
                    # Reset file pointer
                    file2.seek(0)
                    df2 = pd.read_csv(file2, sep=';', encoding='utf-8')
                    st.write("Table 2 Preview:")
                    st.dataframe(df2.head())
                    st.write(f"Number of rows: {len(df2)}")
                    st.write("Columns:", df2.columns.tolist())
                except Exception as e:
                    st.error(f"Error reading Table 2: {str(e)}")
                    try:
                        file2.seek(0)
                        st.code(file2.read().decode('utf-8')[:500])
                    except:
                        pass
            
        if file1 and file2:
            merged_df = load_and_process_tables(file1, file2)
            if merged_df is not None:
                st.write("Merged Data Preview:")
                st.dataframe(merged_df.head())
                
                if st.button("Run Classification"):
                    if 'Type' not in merged_df.columns:
                        st.error("'Type' column not found in merged data")
                    else:
                        st.info("Classification model training...")
                        # Show data distribution
                        st.write("Type Distribution:")
                        type_dist = merged_df['Type'].value_counts()
                        st.bar_chart(type_dist)
                        
                        # Show statistics
                        st.write("Dataset Statistics:")
                        st.write(f"Total samples: {len(merged_df)}")
                        st.write("Class distribution:")
                        for class_name, count in type_dist.items():
                            st.write(f"- {class_name}: {count} ({count/len(merged_df)*100:.1f}%)")
    with tab3:
        st.header("Task 3: Parts Similarity Analysis")
        parts_file = st.file_uploader("Upload Parts.csv", type=['csv'])
    
    if parts_file:
        try:
            # Reset file pointer
            parts_file.seek(0)
            
            # Read CSV with correct parameters
            df = pd.read_csv(parts_file,
                           sep=';',  # Use semicolon separator
                           encoding='utf-8',
                           header=0,
                           skipinitialspace=True)
            
            st.write("Parts Data Preview:")
            st.dataframe(df.head())
            st.write(f"Number of rows: {len(df)}")
            st.write("Columns:", df.columns.tolist())
            
            if st.button("Find Similar Parts"):
                with st.spinner('Analyzing parts similarity...'):
                    # Make sure we have a description column
                    desc_col = 'DESCRIPTION' if 'DESCRIPTION' in df.columns else df.columns[1]
                    
                    # Calculate similarities for all parts
                    similar_parts = find_similar_parts(df, description_col=desc_col)
                    st.success("Analysis complete!")
                    
                    # Display results for all parts
                    for part_idx, similar_items in similar_parts.items():
                        part_description = df.loc[part_idx, desc_col]
                        
                        # Create an expandable section for each part
                        with st.expander(f"Part: {part_description}"):
                            st.write(f"**Top {len(similar_items)} similar parts:**")
                            
                            # Display similar parts in a table
                            similar_data = []
                            for item in similar_items:
                                similar_data.append({
                                    'Part ID': item['part_id'],
                                    'Description': item['description'],
                                    'Similarity Score': f"{item['similarity']:.2f}"
                                })
                            
                            # Convert to DataFrame for better display
                            similar_df = pd.DataFrame(similar_data)
                            st.dataframe(similar_df)
                            
                            # Add a bar chart for visualization
                            chart_data = pd.DataFrame({
                                'Description': [item['description'] for item in similar_items],
                                'Similarity': [item['similarity'] for item in similar_items]
                            })
                            st.bar_chart(chart_data.set_index('Description'))
                        
        except Exception as e:
            st.error(f"Error processing Parts file: {str(e)}")
            try:
                parts_file.seek(0)
                st.write("File content preview:")
                st.code(parts_file.read().decode('utf-8')[:500])
            except:
                st.error("Could not show file preview")

    
    with tab4:
        st.header("Task 4: Timestamp Difference")
        col1, col2 = st.columns(2)
        with col1:
            ts1 = st.text_input("Timestamp 1 (YYYY/MM/DD HH:MM)", "2023/01/01 12:00")
        with col2:
            ts2 = st.text_input("Timestamp 2 (YYYY/MM/DD HH:MM)", "2023/01/02 15:30")
            
        if st.button("Calculate Hours"):
            hours = calculate_hours(ts1, ts2)
            st.success(f"Hour difference: {hours} hours")
    
    with tab5:
        st.header("Task 5: Business Hours Difference")
        col1, col2 = st.columns(2)
        with col1:
            ts1_bus = st.text_input("Start Time (YYYY/MM/DD HH:MM)", "2023/01/01 09:00")
        with col2:
            ts2_bus = st.text_input("End Time (YYYY/MM/DD HH:MM)", "2023/01/02 17:00")
            
        if st.button("Calculate Business Hours"):
            hours = calculate_hours(ts1_bus, ts2_bus, business_hours=True)
            st.success(f"Business hours difference: {hours} hours")

if __name__ == "__main__":
    main() 