import streamlit as st

# --- Titulo da Pagiga ---#
st.title('Calculadora Streamlit')

# --- Campo do primeiro numero --- #
num_1 = st.number_input(label='Digite o primeiro numero', format='%0f')

# --- Campo do segundo numero --- #
num_2 = st.number_input(label='Digite o segundo numero', format='%0f')

# --- Colunas --- #
colunas = st.columns(4)

# --- Botao de soma --- #
with colunas[0]:
    if st.button(label='Soma', use_container_width=True):
        resultado = num_1 + num_2
        st.success(f'Resultado: {resultado}')

# --- Botao de subtracao --- #
with colunas[1]:
    if st.button(label='Subtracao', use_container_width=True):
        resultado = num_1 - num_2
        st.success(f'Resultado: {resultado}')

# --- Botao de multiplicacao --- #
with colunas[2]:
    if st.button(label='Multiplicacao', use_container_width=True):
        resultado = num_1 * num_2
        st.success(f'Resultado: {resultado}')

# --- Botao de Divisao --- #
with colunas[3]:
    if st.button(label='Divisao', use_container_width=True):
        if num_2 != 0:
            resultado = num_1 / num_2
            st.success(f'Resultado: {resultado}')
        else:
            st.success('Nao se pode dividir por 0')

