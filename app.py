

import os
import streamlit as st



st.set_page_config(page_title="Meu Portfólio", page_icon="💻", layout="centered")

# Caminho da imagem (pasta "imagens" ao lado do app.py)
PASTA_DO_PROJETO = os.path.dirname(os.path.abspath(__file__))
CAMINHO_IMAGEM = os.path.join(PASTA_DO_PROJETO, "imagens", "tecnologia.png")


st.title("💻 Portfólio de um Estudante de Informática")
st.header("Seja bem-vindo(a) ao meu site!")
st.write("Aqui você conhece um pouco da minha trajetória, minhas habilidades "
         "e ainda pode interagir com a página. Fique à vontade para explorar!")


if os.path.exists(CAMINHO_IMAGEM):
    st.image(CAMINHO_IMAGEM, caption="Tecnologia e programação")
else:
    st.warning("Imagem não encontrada. Coloque 'tecnologia.png' na pasta 'imagens'.")

st.divider()

st.subheader("👤 Sobre mim")
st.write("""
Olá! Sou estudante do curso técnico em Informática e sou apaixonadoa por tecnologia.
Desde cedo me interessei por computadores e por entender como os programas funcionam.
Gosto de aprender coisas novas e de resolver problemas usando lógica e criatividade.
Estou sempre buscando evoluir meus conhecimentos em programação e redes de computadores.
Meu objetivo é construir uma carreira sólida na área e contribuir com projetos que
facilitem a vida das pessoas por meio da tecnologia.
""")

st.divider()


st.subheader("🎓 Minha formação")
st.write("**Curso:** Técnico em Informática")
st.write("**Instituição:** Instituto Federal de Mato Grosso do Sul (IFMS)")
st.write("**Período:** 3º ano")

st.write("**Disciplinas de que mais gosto:**")
disciplinas_favoritas = [
    "Programação",
    "Banco de Dados",
    "Redes de Computadores",
    "Lógica de Programação",
]
for disciplina in disciplinas_favoritas:
    st.markdown(f"- {disciplina}")

st.divider()


st.subheader("🛠️ Minhas habilidades")

st.write("**Habilidades e conhecimentos:**")
habilidades = ["Python", "HTML e CSS", "Manutenção de computadores", "Banco de Dados (SQL)"]
for habilidade in habilidades:
    st.markdown(f"- {habilidade}")

st.write("**Hobbies e atividades favoritas:**")
hobbies = ["Jogar videogame", "Ouvir música", "Assistir séries e filmes"]
for hobby in hobbies:
    st.markdown(f"- {hobby}")

st.write("**Área em que gostaria de trabalhar:**")
st.write("Tenho interesse em trabalhar com desenvolvimento de software, criando "
         "sistemas e aplicações web que resolvam problemas reais. Também gosto da "
         "área de dados, pois acho fascinante transformar informações em decisões.")

st.divider()


st.subheader("🙋 Conheça o visitante")

nome_visitante = st.text_input("Qual é o seu nome?")
idade_visitante = st.number_input("Qual é a sua idade?", min_value=0, max_value=120, value=18, step=1)
curso_interesse = st.selectbox(
    "Qual curso você tem interesse?",
    ["Informática", "Administração", "Eletrotécnica", "Edificações"],
)
mensagem_visitante = st.text_area("Deixe uma mensagem:")

if st.button("Exibir informações"):
    st.success("Informações recebidas!")
    st.write(f"**Nome:** {nome_visitante if nome_visitante else 'Não informado'}")
    st.write(f"**Idade:** {idade_visitante} anos")
    st.write(f"**Curso de interesse:** {curso_interesse}")
    st.write(f"**Mensagem:** {mensagem_visitante if mensagem_visitante else 'Nenhuma mensagem'}")

  
    if idade_visitante >= 18:
        st.info("Você é maior de idade.")
    else:
        st.info("Você é menor de idade.")

st.divider()

st.subheader("🧮 Calculadora")

primeiro_numero = st.number_input("Primeiro número", value=0.0, key="num1")
segundo_numero = st.number_input("Segundo número", value=0.0, key="num2")
operacao = st.selectbox("Operação", ["Adição", "Subtração", "Multiplicação", "Divisão"])

if st.button("Calcular"):
    if operacao == "Adição":
        resultado = primeiro_numero + segundo_numero
        st.success(f"Resultado: {resultado}")
    elif operacao == "Subtração":
        resultado = primeiro_numero - segundo_numero
        st.success(f"Resultado: {resultado}")
    elif operacao == "Multiplicação":
        resultado = primeiro_numero * segundo_numero
        st.success(f"Resultado: {resultado}")
    else:
        
        if segundo_numero == 0:
            st.error("Erro: não é possível dividir por zero.")
        else:
            resultado = primeiro_numero / segundo_numero
            st.success(f"Resultado: {resultado}")

st.divider()
st.caption("Portfólio desenvolvido com Python e Streamlit.")
