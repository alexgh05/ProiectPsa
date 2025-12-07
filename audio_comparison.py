"""
Audio File Comparison Tool
Main script that compares two audio files and determines their similarity.
Reads .wav files from Audio_Files folder and allows interactive selection.
"""

import sys
from feature_extractor import extract_features
from similarity_calculator import compute_similarity, compute_overall_similarity
from result_printer import print_results
from file_selector import get_selected_files


def main():
    print("="*70)
    print("AUDIO FILE COMPARISON TOOL")
    print("="*70)
    
    # Get selected files from Audio_Files folder
    file1, file2 = get_selected_files()
    
    if not file1 or not file2:
        print("\nError: Could not select files. Exiting.")
        sys.exit(1)
    
    print("\n" + "="*70)
    print("Loading and processing audio files...")
    print(f"File 1: {file1}")
    print(f"File 2: {file2}")
    
    # Extract features from both files
    features1, sr1 = extract_features(file1)
    features2, sr2 = extract_features(file2)
    
    print(f"\nSample rates: File 1 = {sr1} Hz, File 2 = {sr2} Hz")
    print("Extracting audio features...")
    
    # Compute similarities
    similarities = compute_similarity(features1, features2)
    
    # Compute overall similarity
    overall_similarity = compute_overall_similarity(similarities)
    
    # Print results
    print_results(similarities, features1, features2, overall_similarity)


if __name__ == "__main__":
    main()

