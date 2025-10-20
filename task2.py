import pandas as pd
import plotly.express as px
import plotly.subplots as ps

DATA_PATH = 'data/SuperMarketAnalysis.csv'


def main():
    data = pd.read_csv(DATA_PATH)

    women_data = data[data['Gender'] == 'Female']

    product_counts = women_data['Product line'].value_counts().reset_index()
    product_counts.columns = ['Product Line', 'Purchase Count']

    most_popular_product = product_counts.iloc[0]

    bar_fig = px.bar(
        product_counts,
        x='Product Line',
        y='Purchase Count',
        title='Популярность товаров среди женщин',
        labels={'Product Line': 'Товарная категория', 'Purchase Count': 'Количество покупок'},
        color='Purchase Count',
        color_continuous_scale='viridis'
    )
    bar_fig.update_layout(xaxis_tickangle=-45)

    pie_fig = px.pie(
        product_counts,
        names='Product Line',
        values='Purchase Count',
        title='Распределение покупок по товарным категориям (женщины)'
    )

    fig = ps.make_subplots(
        rows=1,
        cols=2,
        subplot_titles=('Количество покупок по категориям', 'Доля покупок по категориям'),
        specs=[[{"type": "bar"}, {"type": "pie"}]]
    )

    for trace in bar_fig.data:
        fig.add_trace(trace, row=1, col=1)

    for trace in pie_fig.data:
        fig.add_trace(trace, row=1, col=2)

    fig.update_layout(height=500, showlegend=True)
    fig.show()

    print("Топ-5 самых популярных товаров среди женщин:")
    print("=" * 50)
    for i, row in product_counts.head().iterrows():
        print(f"{i + 1}. {row['Product Line']}: {row['Purchase Count']} покупок")

    print("\n" + "=" * 50)
    print(f"Самый популярный товар среди женщин: '{most_popular_product['Product Line']}'")
    print(f"Количество покупок: {most_popular_product['Purchase Count']}")

    print(f"\nОбщее количество покупок женщинами: {len(women_data)}")
    print(f"Количество уникальных товарных категорий: {len(product_counts)}")

    return most_popular_product


if __name__ == '__main__':
    most_popular = main()