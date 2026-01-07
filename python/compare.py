import os
import sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def load_documents(directory_path):
    """
    Reads all .txt files from the directory.
    Returns:
        documents (list): List of text content.
        filenames (list): List of filenames.
    """
    documents = []
    filenames = []
    
    if not os.path.exists(directory_path):
        print(f"Error: Directory '{directory_path}' not found.")
        return [], []

    print(f"Loading files from: {directory_path}")
    
    for filename in os.listdir(directory_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(directory_path, filename)
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    if content.strip():
                        documents.append(content)
                        filenames.append(filename)
            except Exception as e:
                print(f"Could not read {filename}: {e}")

    return documents, filenames

def compare_docs(directory_path, reference_filename):
    documents, filenames = load_documents(directory_path)
    
    if not documents:
        print("No .txt files found to compare.")
        return

    if reference_filename not in filenames:
        print(f"Error: Reference file '{reference_filename}' not found in the directory.")
        print("Available files:", filenames)
        return

    print(f"\nComparing all documents against: {reference_filename}")
    print("-" * 60)

    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(documents)
    ref_index = filenames.index(reference_filename)
    
    reference_vector = tfidf_matrix[ref_index]

    cosine_scores = cosine_similarity(reference_vector, tfidf_matrix)

    scores_flat = cosine_scores.flatten()

    results = []
    for i, score in enumerate(scores_flat):
        if i == ref_index:
            continue
            
        results.append({
            "filename": filenames[i],
            "score": score,
            "percentage": round(score * 100, 2)
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    print(f"{'Filename':<40} | {'Similarity Score':<15}")
    print("-" * 60)
    
    for res in results:
        print(f"{res['filename']:<40} | {res['percentage']}% ({res['score']:.4f})")

if __name__ == "__main__":
    output_directory = r"D:\prayas\DocCompare\output"
    
    my_reference_file = r"N9.txt" 

    compare_docs(output_directory, my_reference_file)