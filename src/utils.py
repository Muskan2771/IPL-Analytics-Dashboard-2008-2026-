def print_summary(df):
    """
    Quick dataset summary
    """
    print("\n--- DATA SUMMARY ---")
    print("Shape:", df.shape)
    print("\nColumns:\n", df.columns)
    print("\nMissing Values:\n", df.isnull().sum())