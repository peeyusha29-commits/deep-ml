import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    m,n = data.shape
    mu = np.mean(data,axis = 0)
    std= np.std(data, axis = 0)

    standardized_data = np.empty((m,n))

    for i , datum in enumerate(data):
        dataz = (datum - mu)/std
        standardized_data[i] = dataz

    normalized_data = np.empty((m,n))     

    diff = np.max(data,axis =0) - np.min(data, axis=0)
    for j , dates in enumerate(data):
        datazz = ((dates - np.min(data, axis = 0))/diff)
        normalized_data[j] = datazz

    # Your code here
    return np.round(standardized_data,4), np.round(normalized_data,4)