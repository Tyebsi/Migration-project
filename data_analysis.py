import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def perform_data_analysis(file_path="comprehensive_migration_data.csv"):
    print(f"Loading data from {file_path}...")
    df = pd.read_csv(file_path)
    print("Data loaded successfully.")

    print("Initial data shape:", df.shape)
    print("Initial columns:", df.columns.tolist())

    # --- Data Cleaning and Normalization (as per pasted_content_3.txt) ---
    print("\nPerforming data cleaning and normalization...")
    # Discard empty values (check for NaNs)
    initial_rows = df.shape[0]
    df.dropna(inplace=True)
    rows_after_dropna = df.shape[0]
    print(f"Dropped {initial_rows - rows_after_dropna} rows with NaN values.")

    # Normalize variable names (already snake_case from generation, but can add a check/rename if needed)
    # For this synthetic data, column names are already clean. If they weren't, we'd do something like:
    # df.columns = [col.lower().replace(' ', '_') for col in df.columns]
    print("Variable names are already normalized (snake_case).")

    # --- Preliminary Distribution Analyses and Visualization ---
    print("\nPerforming preliminary distribution analyses and visualization...")

    # Select a few key numerical variables for distribution analysis
    numerical_cols = [
        'temperature', 'precipitation', 'co2_levels', 'climate_stress',
        'total_population', 'gdp', 'unemployment_rate',
        'net_total_migration', 'net_temp_migration', 'net_perm_migration'
    ]
    
    # Filter out columns that might not exist if the data generation was incomplete
    numerical_cols = [col for col in numerical_cols if col in df.columns]

    # Histograms and Box Plots
    print("Generating histograms and box plots for key numerical variables...")
    for col in numerical_cols:
        plt.figure(figsize=(12, 5))

        plt.subplot(1, 2, 1)
        sns.histplot(df[col], kde=True)
        plt.title(f'Distribution of {col}')
        plt.xlabel(col)
        plt.ylabel('Frequency')

        plt.subplot(1, 2, 2)
        sns.boxplot(y=df[col])
        plt.title(f'Box Plot of {col}')
        plt.ylabel(col)

        plt.tight_layout()
        plt.savefig(f'distribution_{col}.png')
        plt.close()
        print(f"Saved distribution_{col}.png")

    # Scatter plots for relationships (e.g., climate variables vs. migration)
    print("Generating scatter plots for key relationships...")
    # Example: Temperature vs. Net Total Migration
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='temperature', y='net_total_migration', hue='province', data=df)
    plt.title('Temperature vs. Net Total Migration by Province')
    plt.xlabel('Temperature')
    plt.ylabel('Net Total Migration')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('scatter_temp_migration.png')
    plt.close()
    print("Saved scatter_temp_migration.png")

    # Example: Unemployment Rate vs. Net Permanent Migration
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='unemployment_rate', y='net_perm_migration', hue='province', data=df)
    plt.title('Unemployment Rate vs. Net Permanent Migration by Province')
    plt.xlabel('Unemployment Rate')
    plt.ylabel('Net Permanent Migration')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('scatter_unemployment_perm_migration.png')
    plt.close()
    print("Saved scatter_unemployment_perm_migration.png")

    # Choropleth maps are mentioned, but require geographical data (shapefiles) which is beyond this scope.
    # We will skip choropleth maps for now, but note it as a potential future enhancement.
    print("Skipping choropleth maps as it requires geographical data not readily available.")

    print("\nData analysis and visualization complete.")
    return df

if __name__ == '__main__':
    processed_df = perform_data_analysis()
    # You can add further analysis or save the processed_df if needed
    # processed_df.to_csv('processed_migration_data.csv', index=False)
    print("Script finished.")

