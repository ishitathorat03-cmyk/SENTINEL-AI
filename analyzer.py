def analyze_claim(claim):
    if not claim.strip():
        return {
            "verdict": "No claim provided",
            "score": 0,
            "explanation": "Please enter a claim to analyze."
        }

    # Temporary analysis logic
    return {
        "verdict": "Analysis Pending",
        "score": 50,
        "explanation": f"Claim received successfully: {claim}"
    }