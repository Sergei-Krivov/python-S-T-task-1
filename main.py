# import kagglehub
import pandas as pd


def main():
    path = "data/SuperMarketAnalysis.csv"

    data_file = pd.read_csv(path)
    print("Данные успешно считаны")
    # dict[str, dict[str, dict[float, int]]] <- примерно так
    general_dictionary = dict()

    for index, row in data_file.iterrows():
        city = str(row["City"])
        gender = str(row["Gender"])
        rating = float(row["Rating"])

        if city not in general_dictionary:
            general_dictionary[city] = {}

        if gender not in general_dictionary[city]:
            general_dictionary[city][gender] = {}

        if rating in general_dictionary[city][gender]:
            general_dictionary[city][gender][rating] += 1
        else:
            general_dictionary[city][gender][rating] = 1


    print("q")
        


if __name__ == "__main__":
    main()
