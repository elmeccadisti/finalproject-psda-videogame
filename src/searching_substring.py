import pandas as pd

def linear_search_substring(data: pd.DataFrame, keyword) -> pd.DataFrame:
    if keyword is None:
        keyword = ""
    else:
        keyword = str(keyword).strip().lower()  

    posisi = []
    if keyword:
        names = data["Name"].tolist()
        for i in range(len(names)):
            if pd.notna(names[i]) and keyword in str(names[i]).lower():
                posisi.append(i)
    return data.iloc[posisi].reset_index(drop=True)
