import pandas as pd
import matplotlib.pyplot as plt

def load_data(file_path):
    data = pd.read_csv(file_path)
    return data




if __name__ == '__main__':
    data = load_data('Housing.csv')

    # Example plot
    plt.plot(data['x'], data['y'])
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.title('Sample Plot')
    plt.show()