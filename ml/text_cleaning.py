import re
import os
import json
from dotenv import load_dotenv

# Handle Spacy DLL errors (common on new Python versions)
spacy = None
try:
    import spacy
except ImportError as e:
    print(f"DEBUG: Spacy Import Failed (DLL Error?): {e}")

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
print(f"DEBUG: Loading .env... Key found? {'Yes' if api_key else 'No'}")
if api_key:
    # Print partial key for verification
    safe_key = api_key[:10] + "..." if len(api_key) > 10 else "***"
    print(f"DEBUG: Key starts with: {safe_key}")

client = None
if OpenAI and api_key:
    try:
        client = OpenAI(api_key=api_key)
        print("DEBUG: OpenAI Client initialized successfully.")
    except Exception as e:
        print(f"DEBUG: Validation Error: {e}")


nlp = None
if spacy:
    try:
        nlp = spacy.load("fr_core_news_sm")
    except Exception:
        try:
            nlp = spacy.load("en_core_web_sm")
        except Exception as e:
            print(f"DEBUG: Could not load spacy model: {e}")

def extract_with_llm(text):
    if not client:
        print("DEBUG: Client is None, skipping LLM.")
        return None
        
    print(f"DEBUG: Calling OpenAI... Text len: {len(text)}")
    system_prompt = """
    You are an expert HR Assistant. Extract candidate information from the CV text.
    Return ONLY a valid JSON object with these keys:
    - name (string, full name)
    - email (string)
    - phone (string)
    - profile (string, e.g. 'Senior Python Developer')
    - skills (string, comma separated)
    - experience (string, summary)
    
    If a field is not found, use empty string.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"CV Content:\n{text[:3000]}"} # Limit tokens
            ],
            temperature=0.1,
            max_tokens=500
        )
        content = response.choices[0].message.content
        print(f"DEBUG: OpenAI Reponse: {content}")
        return json.loads(content)
    except Exception as e:
        print(f"DEBUG: LLM Extraction Error: {e}")
        # Print full error details if possible
        return None

def parse_cv_text(text):
    # 0. Try LLM First (Smarter)
    if client:
        llm_data = extract_with_llm(text)
        if llm_data and (llm_data.get('name') or llm_data.get('email')):
            print("LLM Extraction Success")
            return llm_data

    # Fallback to Regex/Spacy
    data = {
        'name': '',
        'email': '',
        'phone': '',
        'skills': '',
        'profile': '',
    }
    
    if not text:
        return data

    # 1. Email Extraction (Robust)
    email_match = re.search(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
    if email_match:
        data['email'] = email_match.group(0)

    # 2. Phone Extraction (Broader regex)
    # Matches formats like +33 6 12 34 56 78, 06.12.34.56.78, 0612345678
    phone_match = re.search(r'(?:(?:\+|00)\d{1,3}[\s.-]?)?(?:0|\(0\))?[1-9](?:[\s.-]?\d{2}){4}', text)
    if phone_match:
        data['phone'] = phone_match.group(0)
    else:
        # Very broad fallback for international numbers
        broad_phone = re.search(r'[\+\(]?[0-9][0-9 .\-\(\)]{8,}[0-9]', text)
        if broad_phone and len(broad_phone.group(0)) > 9:
             data['phone'] = broad_phone.group(0)

    # 3. Name Extraction
    # Strategy: SpaCy first, then Heuristic (First valid line)
    name_found = False
    if nlp:
        try:
            doc = nlp(text[:1000]) # Scan first 1000 chars
            for ent in doc.ents:
                if ent.label_ == "PER":
                    # Filter out noise (single words often aren't full names)
                    if " " in ent.text and len(ent.text) > 3:
                        data['name'] = ent.text.strip()
                        name_found = True
                        break
        except Exception:
            pass
    
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    
    # Fallback Name: Look at first 5 lines
    if not name_found and lines:
        for i, line in enumerate(lines[:5]):
            # Skip lines that look like headers or contacts
            if "@" in line or "cv" in line.lower() or "curriculum" in line.lower() or "resume" in line.lower():
                continue
            if len(line) < 30 and len(line.split()) >= 2 and not any(char.isdigit() for char in line):
                 data['name'] = line.title()
                 name_found = True
                 break

    # 4. Profile Guessing
    if lines:
        for line in lines[:10]:
             # Skip the name line if we found it
             if data['name'] and data['name'] in line:
                 continue
             # Skip contacts
             if "@" in line or (data['phone'] and data['phone'] in line):
                 continue
             # Heuristic: Profile usually short, no numbers, distinct keywords
             if 4 < len(line) < 50 and not any(char.isdigit() for char in line):
                 # Avoid "Address", "Date", etc.
                 if "rue" not in line.lower() and "avenue" not in line.lower():
                     data['profile'] = line
                     break
    
    # 5. Skills (Extended Keywords + fuzzy match logic simulated)
    keywords = [
        # Dev
        "python", "django", "flask", "java", "spring", "javascript", "react", "vue", "angular", "node",
        "html", "css", "sql", "mysql", "postgresql", "mongodb", "docker", "kubernetes", "aws", "azure", "git",
        "php", "symfony", "laravel", "c#", ".net", "c++", "ruby", "rails", "swift", "kotlin",
        # Data
        "machine learning", "deep learning", "nlp", "tensorflow", "pytorch", "scikit-learn", "pandas", "numpy",
        "data science", "data analysis", "big data", "hadoop", "spark", "power bi", "tableau",
        # Soft / Business
        "management", "agile", "scrum", "kanban", "communication", "leadership", "anglais", "français",
        "marketing", "seo", "sales", "finance", "comptabilité", "excel", "word", "powerpoint"
    ]
    
    found = set()
    text_lower = text.lower()
    for word in keywords:
        # Simple word boundary check
        pattern = r'\b' + re.escape(word) + r'\b'
        if re.search(pattern, text_lower):
            found.add(word.capitalize())
            
    data['skills'] = ", ".join(sorted(list(found)))

    return data
