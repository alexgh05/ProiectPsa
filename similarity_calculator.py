"""
Similarity Calculation Module
Computes similarity scores between audio feature sets using scipy.
"""

import numpy as np
from scipy.spatial.distance import cosine
from scipy.stats import pearsonr


def compute_similarity(features1, features2):
    """
    Compute similarity scores between two feature sets.
    
    Args:
        features1: Dictionary of features from first audio file
        features2: Dictionary of features from second audio file
        
    Returns:
        Dictionary containing similarity scores for each feature
    """
    similarities = {}
    
    for feature_name in features1.keys():
        if feature_name not in features2:
            continue
            
        feat1 = features1[feature_name]
        feat2 = features2[feature_name]
        
        # Handle scalar values (tempo, zcr, etc.)
        if np.isscalar(feat1) and np.isscalar(feat2):
            # Normalize and compute similarity for scalars
            max_val = max(abs(feat1), abs(feat2), 1e-10)
            similarity = 1 - abs(feat1 - feat2) / max_val
            # Handle NaN/Inf values
            if np.isnan(similarity) or np.isinf(similarity):
                similarity = 0.0
            similarities[feature_name] = max(0.0, min(1.0, similarity))
        else:
            # Handle vector features
            # Ensure same length
            min_len = min(len(feat1), len(feat2))
            feat1 = feat1[:min_len]
            feat2 = feat2[:min_len]
            
            # Normalize features
            feat1_norm = (feat1 - np.mean(feat1)) / (np.std(feat1) + 1e-10)
            feat2_norm = (feat2 - np.mean(feat2)) / (np.std(feat2) + 1e-10)
            
            # Compute cosine similarity (1 - cosine distance)
            try:
                cosine_sim = 1 - cosine(feat1_norm, feat2_norm)
                # Handle NaN values from cosine similarity
                if np.isnan(cosine_sim) or np.isinf(cosine_sim):
                    # If vectors are identical or very similar, cosine similarity might be NaN
                    # Check if vectors are similar
                    if np.allclose(feat1_norm, feat2_norm, atol=1e-6):
                        cosine_sim = 1.0
                    else:
                        cosine_sim = 0.0
            except:
                cosine_sim = 0.0
            
            # Compute Pearson correlation
            try:
                pearson_corr, _ = pearsonr(feat1_norm, feat2_norm)
                if np.isnan(pearson_corr) or np.isinf(pearson_corr):
                    pearson_corr = 0.0
                else:
                    pearson_corr = (pearson_corr + 1) / 2  # Normalize to [0, 1]
            except:
                pearson_corr = 0.0
            
            # Average of cosine similarity and Pearson correlation
            final_score = (cosine_sim + pearson_corr) / 2
            # Ensure valid value
            if np.isnan(final_score) or np.isinf(final_score):
                final_score = 0.0
            
            similarities[feature_name] = max(0.0, min(1.0, final_score))
    
    return similarities


def compute_overall_similarity(similarities):
    """
    Compute overall weighted similarity score.
    
    Args:
        similarities: Dictionary of feature-wise similarity scores
        
    Returns:
        Overall similarity score (0.0 to 1.0)
    """
    # Give more weight to important features
    weights = {
        'mfcc': 0.25,
        'chroma': 0.20,
        'mel_spectrogram': 0.15,
        'spectral_contrast': 0.10,
        'tonnetz': 0.10,
        'tempo': 0.08,
        'spectral_centroid': 0.05,
        'spectral_rolloff': 0.04,
        'rms': 0.02,
        'zcr': 0.01
    }
    
    weighted_sum = 0
    total_weight = 0
    
    for feature_name, score in similarities.items():
        # Skip NaN or Inf values
        if np.isnan(score) or np.isinf(score):
            continue
        weight = weights.get(feature_name, 0.05)
        weighted_sum += score * weight
        total_weight += weight
    
    overall = weighted_sum / total_weight if total_weight > 0 else 0.0
    # Ensure valid value
    if np.isnan(overall) or np.isinf(overall):
        overall = 0.0
    return overall

