from src.data_processing import load_and_process_data
from src.eda import perform_eda
from src.model import train_model

def main():
    path = "data/logistics_data.csv"

    df = load_and_process_data(path)

    print("\nProcessed Data:")
    print(df.head())

    perform_eda(df)

    model = train_model(df)

if __name__ == "__main__":
    main()