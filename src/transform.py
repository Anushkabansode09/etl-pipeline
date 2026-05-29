import pandas as pd

def transform(df: pd.DataFrame) -> dict:
    print("[TRANSFORM] Starting transformations...")

    # --- 1. Respondents table ---
    respondents = df[[
        'ResponseId', 'Country', 'Age', 'EdLevel', 'Employment',
        'YearsCode', 'WorkExp', 'DevType', 'OrgSize'
    ]].copy()

    respondents.rename(columns={'ResponseId': 'response_id'}, inplace=True)

    respondents['YearsCode'] = respondents['YearsCode'].replace({
        'Less than 1 year': 0,
        'More than 50 years': 51
    })
    respondents['WorkExp'] = respondents['WorkExp'].replace({
        'Less than 1 year': 0,
        'More than 50 years': 51
    })
    respondents['YearsCode'] = pd.to_numeric(respondents['YearsCode'], errors='coerce')
    respondents['WorkExp'] = pd.to_numeric(respondents['WorkExp'], errors='coerce')

    respondents.drop_duplicates(subset='response_id', inplace=True)
    print(f"[TRANSFORM] Respondents: {respondents.shape}")

    # --- 2. Salaries table ---
    salaries = df[[
        'ResponseId', 'Currency', 'ConvertedCompYearly', 'Country'
    ]].copy()

    salaries.rename(columns={'ResponseId': 'response_id'}, inplace=True)
    salaries = salaries[salaries['ConvertedCompYearly'].notna()]
    salaries = salaries[salaries['ConvertedCompYearly'] < 5_000_000]
    salaries['ConvertedCompYearly'] = pd.to_numeric(salaries['ConvertedCompYearly'], errors='coerce')
    print(f"[TRANSFORM] Salaries: {salaries.shape}")

    # --- 3. Technologies table ---
    tech = df[['ResponseId', 'LanguageHaveWorkedWith']].copy()
    tech.rename(columns={'ResponseId': 'response_id'}, inplace=True)
    tech = tech[tech['LanguageHaveWorkedWith'].notna()]

    tech['language'] = tech['LanguageHaveWorkedWith'].str.split(';')
    tech = tech.explode('language')
    tech['language'] = tech['language'].str.strip()
    tech.drop(columns=['LanguageHaveWorkedWith'], inplace=True)
    print(f"[TRANSFORM] Technologies (exploded): {tech.shape}")

    print("[TRANSFORM] Done.")
    return {
        'respondents': respondents,
        'salaries': salaries,
        'technologies': tech
    }