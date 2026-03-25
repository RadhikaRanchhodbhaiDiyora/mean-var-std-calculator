import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    # Convert list to 3x3 numpy array
    matrix = np.array(list).reshape(3, 3)
    
    # Create result dictionary with all calculations
    result = {
        'mean': [
            np.mean(matrix, axis=0).tolist(),
            np.mean(matrix, axis=1).tolist(),
            float(np.mean(matrix))  # Convert to float for consistent type
        ],
        'variance': [
            np.var(matrix, axis=0).tolist(),
            np.var(matrix, axis=1).tolist(),
            float(np.var(matrix))
        ],
        'standard deviation': [
            np.std(matrix, axis=0).tolist(),
            np.std(matrix, axis=1).tolist(),
            float(np.std(matrix))
        ],
        'max': [
            np.max(matrix, axis=0).tolist(),
            np.max(matrix, axis=1).tolist(),
            int(np.max(matrix)) if np.max(matrix).dtype.kind in 'iu' else float(np.max(matrix))
        ],
        'min': [
            np.min(matrix, axis=0).tolist(),
            np.min(matrix, axis=1).tolist(),
            int(np.min(matrix)) if np.min(matrix).dtype.kind in 'iu' else float(np.min(matrix))
        ],
        'sum': [
            np.sum(matrix, axis=0).tolist(),
            np.sum(matrix, axis=1).tolist(),
            float(np.sum(matrix))
        ]
    }
    
    return result
