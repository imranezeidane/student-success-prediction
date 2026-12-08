def check_missing_values(data):
"""Compter les valeurs manquantes par colonne."""
return data.isnull().sum()
def clean_data(data):
"""Supprimer les lignes contenant des valeurs manquantes."""
return data.dropna()

already added

