#жобанын аты Olist сатылым дерегн талдау
from pathlib import Path
import pandas as pd

#1Жобаның түбірлік қалтасын табу (скрипт src/ немесе scr/ ішінде тұрса)
project_root = Path(__file__).resolve().parents[1]
raw_dir = project_root / "data" / "raw"
processed_dir = project_root / "data" / "processed"

#Қажетті қалталар бар ма, жоқ па — тексеріп, болмаса жасау
processed_dir.mkdir(parents=True, exist_ok=True)

if not raw_dir.exists():
    raise FileNotFoundError(f"raw қалтасы табылмады: {raw_dir}")

#2 Барлық CSV файлдарды сөздікке (datasets) жүктеу
datasets = {}

for csv_path in sorted(raw_dir.glob("*.csv")):
    table_name = csv_path.stem
    df = pd.read_csv(csv_path)
    datasets[table_name] = df
    print(f"Жүктелді: {csv_path.name} -> жол: {len(df)}, баған: {len(df.columns)}")

print("\nЖүктелген кестелер тізімі:", list(datasets.keys()))

print("\nКЕСТЕЛЕРДІҢ САПАСЫН ТЕКСЕРУ")

for name, df in datasets.items():
    missing_total = int(df.isna().sum().sum())
    duplicates_total = int(df.duplicated().sum())
    print(f"- {name}: жол={len(df)}, бос ұяшық={missing_total}, дубликат={duplicates_total}")

    # Егер бос мән болса, қай бағанда екенін көрсету
    if missing_total > 0:
        missing_cols = df.isna().sum()
        missing_cols = missing_cols[missing_cols > 0]
        print("  Бос мәндер бар бағандар:", missing_cols.to_dict())

#Дайын болған бөлімдер (.csv файлдарды оқу, бос мәндер мен дубликаттарды тексеру).

#Келесыде енды Деректерды Тазалау, Бырыктыру