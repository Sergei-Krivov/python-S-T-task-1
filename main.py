import kagglehub
import numpy as np
import pandas as pd
import os


def main():
    # path = kagglehub.dataset_download("faresashraf1001/supermarket-sales")
    path = "data/SuperMarketAnalysis.csv"

    data_file = pd.read_csv(path)
    print("Данные успешно считаны")

    dictionary_with_city = dict()

    filtered_data_by_city = list()

    print(data_file)


if __name__ == "__main__":
    main()
