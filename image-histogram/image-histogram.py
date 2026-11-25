def image_histogram(image: list) -> list:
    """
    Returns a list of intensity and count pairs.
    """
    counts = {}
    
    # Count the frequency of each intensity value
    for row in image:
        for intensity in row:
            counts[intensity] = counts.get(intensity, 0) + 1
            
    # Return a sorted list of [intensity, count] pairs
    return [[intensity, count] for intensity, count in sorted(counts.items())]