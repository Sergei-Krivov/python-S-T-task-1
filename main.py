# import kagglehub
import pandas as pd
import plotly.express as px
import plotly.subplots as ps
import plotly.graph_objects as go

DATA_PATH = 'data/SuperMarketAnalysis.csv'


def main():
    pd.options.plotting.backend = 'plotly'

    data = pd.read_csv(DATA_PATH)
    subset = data[['City', 'Gender', 'Rating']]

    cr_mean = subset.groupby(['City', 'Gender'])['Rating'].mean().reset_index()
    cr_median = subset.groupby(['City', 'Gender'])['Rating'].median().reset_index()

    mean_bar = px.bar(cr_mean, x='City', y='Rating', color='Gender', barmode='group')
    median_bar = px.bar(cr_median, x='City', y='Rating', color='Gender', barmode='group')

    fig = ps.make_subplots(rows=1, cols=2, subplot_titles=('Среднее', 'Медиана'))
    fig.add_trace(mean_bar.data[0], row=1, col=1)
    fig.add_trace(mean_bar.data[1], row=1, col=1)
    fig.add_trace(median_bar.data[0], row=1, col=2)
    fig.add_trace(median_bar.data[1], row=1, col=2)

    fig.show()

    print('Среднее:\n', cr_mean)
    print('Медиана:\n', cr_median)


if __name__ == '__main__':
    main()
