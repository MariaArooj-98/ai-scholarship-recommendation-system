def check_eligibility(*, today, deadline, citizenship, level, allowed_citizenships,
                      allowed_levels, required_documents, available_documents):
    """Return explicit eligibility reasons and report missing documents separately."""
    reasons = []
    if today > deadline:
        reasons.append("deadline passed")
    if allowed_citizenships is not None and citizenship.upper() not in allowed_citizenships:
        reasons.append("citizenship criterion not met")
    if allowed_levels is not None and level.casefold() not in allowed_levels:
        reasons.append("academic level criterion not met")
    missing = sorted(set(required_documents) - set(available_documents))
    return {"eligible": not reasons, "reasons": reasons, "missing_documents": missing}
