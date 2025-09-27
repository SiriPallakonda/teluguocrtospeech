import pandas as pd
import difflib
from datetime import datetime
import os

def load_dataset(dataset_path="telugu_books_dataset.csv"):
    """
    Load the Telugu books dataset
    """
    try:
        if os.path.exists(dataset_path):
            df = pd.read_csv(dataset_path)
            return df
        else:
            # Create a sample dataset if file doesn't exist
            return create_sample_dataset(dataset_path)
    except Exception as e:
        raise Exception(f"Failed to load dataset: {str(e)}")

def create_sample_dataset(dataset_path="telugu_books_dataset.csv"):
    """
    Create a comprehensive Telugu books dataset using the parsed real data
    This function is now deprecated as we use the real dataset created by dataset_parser.py
    """
    # The real dataset is already created by dataset_parser.py
    # If dataset file doesn't exist, return empty DataFrame to trigger data loading issue
    if not os.path.exists(dataset_path):
        print(f"Warning: {dataset_path} not found. Please run dataset_parser.py to generate the dataset.")
        return pd.DataFrame()
    
    # Load the existing real dataset
    try:
        df = pd.read_csv(dataset_path, encoding='utf-8')
        return df
    except Exception as e:
        print(f"Error loading real dataset: {str(e)}")
        return pd.DataFrame()

def find_text_in_dataset(query_text, dataset, similarity_threshold=0.3):
    """
    Find matching text in the dataset using fuzzy string matching
    """
    if dataset.empty or not query_text.strip():
        return []
    
    matches = []
    query_text = query_text.strip().lower()
    
    for index, row in dataset.iterrows():
        # Check similarity with preview text
        preview_text = str(row['preview_text']).lower()
        title = str(row['title']).lower()
        
        # Calculate similarity scores
        preview_similarity = difflib.SequenceMatcher(None, query_text, preview_text).ratio()
        title_similarity = difflib.SequenceMatcher(None, query_text, title).ratio()
        
        # Use the higher similarity score
        max_similarity = max(preview_similarity, title_similarity)
        
        if max_similarity >= similarity_threshold:
            match_info = {
                'title': row['title'],
                'author': row['author'],
                'year': row['year'],
                'genre': row['genre'],
                'pages': row['pages'],
                'preview_text': row['preview_text'],
                'pdf_path': row.get('pdf_path', ''),
                'confidence': max_similarity,
                'match_type': 'preview' if preview_similarity > title_similarity else 'title',
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            matches.append(match_info)
    
    # Sort matches by confidence score (descending)
    matches.sort(key=lambda x: x['confidence'], reverse=True)
    
    return matches

def add_book_to_dataset(book_info, dataset_path="telugu_books_dataset.csv"):
    """
    Add a new book to the dataset
    """
    try:
        df = load_dataset(dataset_path)
        new_row = pd.DataFrame([book_info])
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv(dataset_path, index=False, encoding='utf-8')
        return True
    except Exception as e:
        raise Exception(f"Failed to add book to dataset: {str(e)}")

def search_by_author(author_name, dataset):
    """
    Search books by author name
    """
    if dataset.empty:
        return []
    
    author_matches = dataset[dataset['author'].str.contains(author_name, case=False, na=False)]
    return author_matches.to_dict('records')

def search_by_genre(genre, dataset):
    """
    Search books by genre
    """
    if dataset.empty:
        return []
    
    genre_matches = dataset[dataset['genre'].str.contains(genre, case=False, na=False)]
    return genre_matches.to_dict('records')

def get_dataset_statistics(dataset):
    """
    Get basic statistics about the dataset
    """
    if dataset.empty:
        return {}
    
    stats = {
        'total_books': len(dataset),
        'unique_authors': dataset['author'].nunique(),
        'unique_genres': dataset['genre'].nunique(),
        'year_range': f"{dataset['year'].min()} - {dataset['year'].max()}",
        'avg_pages': dataset['pages'].mean(),
        'genres': dataset['genre'].value_counts().to_dict()
    }
    
    return stats
