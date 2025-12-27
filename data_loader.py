import numpy as np


def load_city_data(filename='cityData.txt'):
    data = np.loadtxt(filename)
    city_ids = data[:, 0].astype(int)
    x_coords = data[:, 1]
    y_coords = data[:, 2]
    return city_ids, x_coords, y_coords


def load_distance_matrix(filename='intercityDistance.txt'):
    distance_matrix = np.loadtxt(filename)
    return distance_matrix
