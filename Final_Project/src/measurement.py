"""
Shared historical alignment evaluation functions.

This module provides standardized recommendation
validation and historical alignment metrics.
"""

K_VALUES = [1, 3, 5]
MAX_K = 5
VALID_CATEGORY_IDS = set(['C001', 'C002', 'C003', 'C004', 'C005', 'C006', 'C007', 'C008', 'C009', 'C010', 'C011', 'C012', 'C013', 'C014', 'C015', 'C016', 'C017', 'C018', 'C019', 'C020', 'C021', 'C022', 'C023', 'C024', 'C025', 'C026', 'C027', 'C028', 'C029', 'C030', 'C031', 'C032', 'C033', 'C034', 'C035', 'C036', 'C037', 'C038', 'C039', 'C040', 'C041', 'C042', 'C043', 'C044', 'C045', 'C046', 'C047', 'C048', 'C049', 'C050', 'C051', 'C052', 'C053', 'C054', 'C055', 'C056', 'C057', 'C058', 'C059', 'C060', 'C061', 'C062'])

def validate_recommendations(recommendations):

    if not isinstance(recommendations, list):
        return False, "Output must be a list"

    if len(recommendations) != MAX_K:
        return False, "Incorrect number of recommendations"

    if not all(isinstance(c, str) for c in recommendations):
        return False, "Category IDs must be strings"

    if len(set(recommendations)) != len(recommendations):
        return False, "Duplicate category IDs"

    if not set(recommendations).issubset(VALID_CATEGORY_IDS):
        return False, "Invalid category IDs"

    return True, "Valid recommendations"


def evaluate_recommendations(
    recommendations,
    historical_categories
):

    # Validate recommendation output

    is_valid, message = validate_recommendations(
        recommendations
    )

    if not is_valid:
        raise ValueError(message)

    # Construct historical reference set

    history_set = set(historical_categories)

    if not history_set:
        raise ValueError("Empty historical category set")

    if not history_set.issubset(VALID_CATEGORY_IDS):
        raise ValueError("Invalid historical category IDs")

    results = {}

    # Evaluate different recommendation sizes

    for k in K_VALUES:

        top_k = set(recommendations[:k])

        matches = len(top_k & history_set)

        # Historical alignment metrics

        hit = int(matches > 0)

        precision = matches / k

        recall = matches / len(history_set)

        # Theoretical precision ceiling

        max_precision = min(
            k, len(history_set)
        ) / k

        # Store evaluation results

        results[f"matches@{k}"] = matches

        results[f"hit@{k}"] = hit

        results[f"precision@{k}"] = precision

        results[f"recall@{k}"] = recall

        results[f"max_precision@{k}"] = max_precision

    return results
