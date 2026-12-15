
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Amazon Prime dataset
df = pd.read_csv("data/amazon_prime_titles.csv")

print("\n========== AMAZON PRIME ANALYTICS ==========")

# Dataset information
print("\nDataset Shape:")
print(df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe(include="all"))

print("\nMissing Values:")
print(df.isnull().sum())

print("\nContent Types:")
print(df["type"].value_counts())
