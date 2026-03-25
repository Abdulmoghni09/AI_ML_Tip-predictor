import pandas as pd
import seaborn as sns

# write a function to load data
def load_data():
    df = sns.load_dataset("tips")
    return df 