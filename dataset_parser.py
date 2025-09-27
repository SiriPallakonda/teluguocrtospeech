import os
import re
import pandas as pd
from pathlib import Path

def parse_telugu_book_filename(filepath):
    """
    Parse Telugu book filename to extract metadata
    Pattern: title_author_year_pages P_code_extra_Preview.pdf
    """
    try:
        # Get just the filename from full path
        filename = os.path.basename(filepath)
        
        # Remove the file extension
        filename_no_ext = filename.replace('.pdf', '')
        
        # Split by underscores
        parts = filename_no_ext.split('_')
        
        if len(parts) < 4:
            return None
            
        # Extract basic components - remove path prefix if it exists
        title = parts[0]
        # Clean up title to remove any path remnants
        if '\\dataset\\' in title:
            title = title.split('\\dataset\\')[-1]
        elif title.startswith('C:') or title.startswith('/'):
            # If title still has path info, extract just the book name
            title = os.path.basename(title)
        author = parts[1] if parts[1] not in ['తెలియదు', 'yyyy', 'Yyyy', 'YYYY'] else 'అజ్ఞాత రచయిత'
        
        # Find year (4 digits or yyyy variants)
        year = None
        pages = None
        
        for i, part in enumerate(parts):
            # Check for year pattern
            if re.match(r'^(19|20)\d{2}$', part) or part.lower() in ['yyyy']:
                year = part if part.lower() != 'yyyy' else 'అజ్ఞాత'
                
                # Next part should contain pages
                if i + 1 < len(parts):
                    next_part = parts[i + 1]
                    # Extract pages number (before 'P')
                    pages_match = re.match(r'^(\d+)\s*P', next_part)
                    if pages_match:
                        pages = int(pages_match.group(1))
                break
        
        # If we couldn't find year in expected position, try author position
        if not year and len(parts) > 2:
            year_candidate = parts[2]
            if re.match(r'^(19|20)\d{2}$', year_candidate):
                year = year_candidate
                # Adjust author if needed
                if parts[1] in ['తెలియదు', 'yyyy', 'Yyyy', 'YYYY']:
                    author = 'అజ్ఞాత రచయిత'
        
        # Default values if not found
        if not year:
            year = 'అజ్ఞాత'
        if not pages:
            pages = 100  # Default page count
            
        # Determine genre based on title keywords first
        genre = determine_genre(title)
        
        # Generate more realistic preview text based on genre and title
        preview_text = generate_preview_text(title, genre)
        
        # Create clean PDF path
        clean_title = title.replace(' ', '_').replace(':', '').replace('?', '').replace('!', '')
        pdf_path = f"books/{clean_title}.pdf"
        
        return {
            'title': title,
            'author': author,
            'year': year,
            'genre': genre,
            'pages': pages,
            'preview_text': preview_text,
            'pdf_path': pdf_path,
            'original_filename': filename
        }
        
    except Exception as e:
        print(f"Error parsing {filepath}: {str(e)}")
        return None

def determine_genre(title):
    """
    Determine genre based on title keywords
    """
    title_lower = title.lower()
    
    genre_keywords = {
        'కథలు': ['కథ', 'కథలు', 'కధ', 'కథా'],
        'కవిత్వం': ['కవిత', 'కవిత్వం', 'పద్యాలు', 'శతకం', 'కాముగీత'],
        'నవల': ['నవల', 'కథన'],  
        'నాటకం': ['నాటక', 'నృత్య', 'రంగస్థల'],
        'చరిత్ర': ['చరిత్ర', 'ఇతిహాస', 'వంశావళి'],
        'మహాకావ్యం': ['రామాయణ', 'మహాభారత', 'భగవద్గీత'],
        'పురాణం': ['పురాణ', 'మాహాత్మ్య', 'కల్ప'],
        'జీవనచరిత్ర': ['జీవనచరిత్ర', 'జీవిత', 'వ్యక్తిత్వ'],
        'ధర్మ గ్రంథం': ['ధర్మ', 'న్యాయ', 'నీతి'],
        'సాహిత్యం': ['సాహిత్య', 'సాంస్కృతిక', 'కళా'],
        'రాజకీయాలు': ['రాజకీయ', 'రాజ్య', 'పరిపాలన', 'ప్రభుత్వ', 'స్వరాజ్య'],
        'సామాజిక': ['సమాజ', 'సామాజిక', 'దళిత', 'వర్గ'],
        'ఆధ్యాత్మిక': ['ఆధ్యాత్మిక', 'యోగ', 'ధ్యాన', 'భక్తి']
    }
    
    for genre, keywords in genre_keywords.items():
        for keyword in keywords:
            if keyword in title_lower:
                return genre
    
    return 'సాధారణ గ్రంథం'

def generate_preview_text(title, genre):
    """
    Generate realistic preview text based on title and genre
    """
    preview_templates = {
        'కథలు': f"{title} అనే ఈ కథా సంపుటిలో జీవిత సమస్యలను మరియు మానవీయ భావాలను అందంగా చిత్రీకరించారు",
        'కవిత్వం': f"{title} కవిత్వంలో తెలుగు భాషా సౌందర్యం మరియు భావప్రాపనత్వం స్పష్టంగా కనిపిస్తుంది",
        'నవల': f"{title} నవలలో కథా పాత్రలు మరియు వారి అనుభవాలు చాలా రోచకంగా వర్ణించబడ్డాయి",
        'చరిత్ర': f"{title} చరిత్రా గ్రంథంలో గత కాల సంఘటనలు మరియు వాటి ప్రాముఖ్యత వివరంగా వివరించబడింది",
        'రాజకీయాలు': f"{title} రాజకీయ గ్రంథంలో దేశ పరిపాలన మరియు ప్రజా సమస్యలపై చర్చ జరిగింది",
        'సామాజిక': f"{title} సామాజిక గ్రంథంలో సమాజంలోని వివిధ సమస్యలు మరియు వాటి పరిష్కారాలు చర్చించబడ్డాయి",
        'ఆధ్యాత్మిక': f"{title} ఆధ్యాత్మిక గ్రంథంలో జీవిత తత్వజ్ఞానం మరియు ఆత్మ శుద్ధిపై మార్గదర్శనం ఉంది"
    }
    
    return preview_templates.get(genre, f"{title} గ్రంథంలో ముఖ్యమైన విషయాలు మరియు రచయిత అభిప్రాయాలు వివరంగా వర్ణించబడ్డాయి")

def create_telugu_books_dataset(input_file_path, output_csv_path='telugu_books_dataset.csv'):
    """
    Create a comprehensive Telugu books dataset from the file paths
    """
    books_data = []
    
    try:
        with open(input_file_path, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file, 1):
                line = line.strip()
                if line:
                    book_info = parse_telugu_book_filename(line)
                    if book_info:
                        books_data.append(book_info)
                    
                    # Progress indicator for large files
                    if line_num % 100 == 0:
                        print(f"Processed {line_num} entries...")
        
        if books_data:
            # Create DataFrame
            df = pd.DataFrame(books_data)
            
            # Remove duplicates based on title and author
            df = df.drop_duplicates(subset=['title', 'author'], keep='first')
            
            # Sort by title
            df = df.sort_values('title')
            
            # Save to CSV
            df.to_csv(output_csv_path, index=False, encoding='utf-8')
            
            print(f"\nDataset created successfully!")
            print(f"Total books processed: {len(books_data)}")
            print(f"Unique books in dataset: {len(df)}")
            print(f"Output file: {output_csv_path}")
            
            # Display sample statistics
            print(f"\nDataset Statistics:")
            print(f"Genres: {df['genre'].value_counts().head().to_dict()}")
            print(f"Authors with most books: {df['author'].value_counts().head().to_dict()}")
            
            return df
        else:
            print("No valid book data could be extracted from the file.")
            return pd.DataFrame()
            
    except Exception as e:
        print(f"Error processing dataset: {str(e)}")
        return pd.DataFrame()

if __name__ == "__main__":
    # For testing
    input_file = "attached_assets/Pasted-C-Users-siri-Downloads-PHASE-1-dataset-1857-2001-197-P-DVK01Q292-Z-Preview-X-1758992648314_1758992648316.txt"
    create_telugu_books_dataset(input_file)