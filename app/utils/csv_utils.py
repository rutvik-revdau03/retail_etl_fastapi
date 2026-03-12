import pandas as pd


def dataframe_to_csv(df, file_name):

    df.to_csv(file_name, index=False)

    return file_name