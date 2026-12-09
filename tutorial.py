
import streamlit as st

# ATIVIDADE 1
st.title("Atividade 1 - Média Escolar")
st.divider()

nome_aluno = st.text_input("Nome do aluno")

n1 = st.number_input("Nota 1", 0.0, 10.0)
n2 = st.number_input("Nota 2", 0.0, 10.0)
n3 = st.number_input("Nota 3", 0.0, 10.0)

if st.button("Calcular média"):
    media = (n1 + n2 + n3) / 3

    st.write("Aluno:", nome_aluno)
    st.write(f"Média: {media:.2f}")

    if media >= 7:
        st.success("Aprovado")
    elif media >= 4:
        st.warning("Recuperação")
    else:
        st.error("Reprovado")


# ATIVIDADE 2
st.divider()
st.title("Atividade 2 - Dados do estudante")

nome = st.text_input("Digite seu nome:")
if nome:
    st.write("Olá,", nome)

idade = st.number_input(
    "Digite sua idade:",
    min_value=0,
    max_value=120
)

curso = st.selectbox(
    "Escolha seu curso:",
    ["Informática", "Agricultura", "Administração"]
)


# ATIVIDADE 3
st.divider()
st.title("Atividade 3 - Maior ou menor de idade")

if st.button("Exibir dados"):
    st.write("Nome:", nome)
    st.write("Idade:", idade)
    st.write("Curso:", curso)

    if idade < 18:
        st.warning("Você é menor de idade")
    else:
        st.success("Você é maior de idade")



