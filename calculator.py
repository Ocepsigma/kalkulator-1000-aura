import streamlit as st

st.title("Kalkulator Punya OcepSigma")

# Input angka
num1 = st.number_input("Angka pertama", value=0.0)
num2 = st.number_input("Angka kedua", value=0.0)

# Pilih operasi
operation = st.selectbox(
    "Pilih operasi",
    ["+", "-", "*", "/"]
)

# Tombol hitung
if st.button("Hitung"):
    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        if num2 == 0:
            st.error("Error: Tidak bisa membagi dengan nol!")
            result = None
        else:
            result = num1 / num2

    if result is not None:
        st.success(f"Hasil: {result}")
