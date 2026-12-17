import os

import pandas as pd
import streamlit as st

ARCHIVO = "datos_pc3.csv"

st.title("Datos cargados en la PC3")
st.button("Actualizar")  # al hacer clic se vuelve a leer el archivo

if os.path.exists(ARCHIVO):
  datos = pd.read_csv(ARCHIVO)
  st.metric("Registros", f"{len(datos):,}")
  st.dataframe(datos)
else:
  st.info("Todavía no han llegado datos de la PC2.")