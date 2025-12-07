"""
Result Printing Module
Formats and displays comparison results in a user-friendly way.
"""


def print_results(similarities, features1, features2, overall_similarity):
    """
    Print formatted comparison results.
    
    Args:
        similarities: Dictionary of similarity scores
        features1: Features from first audio file
        features2: Features from second audio file
        overall_similarity: Overall similarity score
    """
    print("\n" + "="*70)
    print("AUDIO COMPARISON RESULTS")
    print("="*70)
    
    print("\nFeature-wise Similarity Scores (0.0 = completely different, 1.0 = identical):")
    print("-"*70)
    
    # Sort by similarity score, filtering out NaN values
    import math
    valid_features = [(name, score) for name, score in similarities.items() 
                     if not (math.isnan(score) or math.isinf(score))]
    sorted_features = sorted(valid_features, key=lambda x: x[1], reverse=True)
    
    for feature_name, score in sorted_features:
        # Ensure score is valid
        if math.isnan(score) or math.isinf(score):
            score = 0.0
        bar_length = int(score * 50)
        bar = "█" * bar_length + "░" * (50 - bar_length)
        print(f"{feature_name:20s} {score:.4f} [{bar}]")
    
    print("\n" + "-"*70)
    
    # Handle NaN/Inf in overall similarity
    import math
    if math.isnan(overall_similarity) or math.isinf(overall_similarity):
        overall_similarity = 0.0
    
    print(f"\nOverall Similarity Score: {overall_similarity:.4f} ({overall_similarity*100:.2f}%)")
    
    # Interpretation
    if overall_similarity >= 0.9:
        interpretation = "Very High Similarity - Files are likely very similar"
    elif overall_similarity >= 0.7:
        interpretation = "High Similarity - Files share many characteristics"
    elif overall_similarity >= 0.5:
        interpretation = "Moderate Similarity - Files have some common features"
    elif overall_similarity >= 0.3:
        interpretation = "Low Similarity - Files are somewhat different"
    else:
        interpretation = "Very Low Similarity - Files are quite different"
    
    print(f"Interpretation: {interpretation}")
    
    # Additional info
    print("\n" + "-"*70)
    print("Additional Information:")
    
    # Extract tempo values, handling both scalar and array cases
    import numpy as np
    tempo1 = features1.get('tempo', 0)
    tempo2 = features2.get('tempo', 0)
    
    # Convert to scalar if it's an array
    if isinstance(tempo1, np.ndarray):
        tempo1 = float(tempo1.item() if tempo1.size > 0 else 0)
    else:
        tempo1 = float(tempo1) if tempo1 != 'N/A' else 0
    
    if isinstance(tempo2, np.ndarray):
        tempo2 = float(tempo2.item() if tempo2.size > 0 else 0)
    else:
        tempo2 = float(tempo2) if tempo2 != 'N/A' else 0
    
    print(f"  Tempo (File 1): {tempo1:.2f} BPM")
    print(f"  Tempo (File 2): {tempo2:.2f} BPM")
    print(f"  Tempo Difference: {abs(tempo1 - tempo2):.2f} BPM")
    
    print("\n" + "="*70)


def validate_wav_files(file1, file2):
    """
    Validate that both input files are .wav files.
    
    Args:
        file1: Path to first file
        file2: Path to second file
        
    Returns:
        bool: True if both are .wav files, False otherwise
    """
    if not file1.lower().endswith('.wav'):
        print(f"Error: {file1} is not a .wav file")
        return False
    
    if not file2.lower().endswith('.wav'):
        print(f"Error: {file2} is not a .wav file")
        return False
    
    return True

