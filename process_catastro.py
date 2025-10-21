import os
import pandas as pd

# === CONFIG ===
DATA_DIR = "data/catastro"
OUTPUT_FILE = "data/plusvalia_por_colonia.csv"

def procesar_catastro():
    frames = []

    # Recorre todos los CSV de la carpeta
    for file in os.listdir(DATA_DIR):
        if file.endswith(".csv"):
            path = os.path.join(DATA_DIR, file)
            print(f"📂 Procesando: {file}")
            try:
                df = pd.read_csv(path, low_memory=False)
            except Exception as e:
                print(f"❌ Error al leer {file}: {e}")
                continue

            # Verifica que las columnas esperadas existan
            columnas = df.columns.str.lower()
            if "colonia" not in columnas or "valor_unitario_suelo" not in columnas:
                print(f"⚠️  {file} no tiene columnas esperadas, se omite.")
                continue

            df.columns = columnas  # normaliza nombres
            df = df[["colonia", "alcaldia", "valor_unitario_suelo"]].dropna()
            df = df[df["valor_unitario_suelo"] > 0]
            frames.append(df)

    # Combinar todos los archivos
    full_df = pd.concat(frames, ignore_index=True)

    # Calcular promedio por colonia y alcaldía
    grouped = (
        full_df.groupby(["alcaldia", "colonia"])["valor_unitario_suelo"]
        .mean()
        .reset_index()
        .rename(columns={"valor_unitario_suelo": "valor_promedio_m2"})
    )

    # Escalar a 0–10 como "plusvalía"
    min_val = grouped["valor_promedio_m2"].min()
    max_val = grouped["valor_promedio_m2"].max()
    grouped["plusvalia_score"] = (
        10 * (grouped["valor_promedio_m2"] - min_val) / (max_val - min_val)
    ).round(2)

    # Guardar resultado
    grouped.to_csv(OUTPUT_FILE, index=False)
    print(f"\n✅ Archivo generado: {OUTPUT_FILE}")
    print(grouped.head(15))

if __name__ == "__main__":
    procesar_catastro()
