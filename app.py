import streamlit as st
import numpy as np
import plotly.graph_objects as go
import pandas as pd

# Configuração da página para telemóveis e computadores
st.set_page_config(
    page_title="Funções Exponenciais - Menongue",
    page_icon="📈",
    layout="wide"
)

# Título Principal e Contextualização
st.title("📈 Protótipo Didático: Estudo das Funções Exponenciais")
st.caption("Ferramenta complementar de aprendizagem para o II Ciclo do Ensino Secundário - Menongue, Angola")

# Navegação por Abas (Módulos Pedagógicos)
aba1, aba2, aba3, aba4, aba5 = st.tabs([
    "📊 1. Laboratório Gráfico", 
    "❓ 2. Descoberta Socrática", 
    "🔍 3. Detetor de Erros", 
    "🌍 4. Vida Prática (Menongue)", 
    "✏️ 5. Resolvedor Assistido"
])

# ---------------------------------------------------------
# ABA 1: LABORATÓRIO GRÁFICO DINÂMICO
# ---------------------------------------------------------
with aba1:
    st.header("Laboratório Dinâmico: $f(x) = a \\cdot b^x$")
    st.write("Altere os parâmetros abaixo para observar a transformação gráfica em tempo real.")
    
    col_ctrl, col_graph = st.columns([1, 2])
    
    with col_ctrl:
        a = st.slider("Valor inicial (a):", min_value=-5.0, max_value=5.0, value=1.0, step=0.5)
        b = st.slider("Base da função (b):", min_value=0.1, max_value=5.0, value=2.0, step=0.1)
        
        st.info(f"**Função Atual:** $f(x) = {a} \\cdot ({b})^x$")
        
        # Diagnóstico rápido do comportamento
        if b > 1:
            st.success("📈 **Comportamento:** Crescimento Exponencial (base $b > 1$).")
        elif 0 < b < 1:
            st.warning("📉 **Comportamento:** Decaimento Exponencial (base $0 < b < 1$).")
        else:
            st.error("⚠️ Base inválida para função exponencial.")
            
        st.write(f"• **Interseção com eixo Y:** $(0, {a})$")
        st.write("• **Assíntota horizontal:** Linha $y = 0$ (o gráfico aproxima-se do eixo X sem o tocar).")

    with col_graph:
        x = np.linspace(-4, 4, 300)
        y = a * (b ** x)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name=f'f(x) = {a} * {b}^x', line=dict(color='blue', width=3)))
        fig.add_hline(y=0, line_dash="dash", line_color="gray", annotation_text="Assíntota y=0")
        fig.add_vline(x=0, line_color="black", line_width=1)
        
        fig.update_layout(
            title="Gráfico da Função Exponencial",
            xaxis_title="Eixo X",
            yaxis_title="Eixo Y",
            template="plotly_white",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------
# ABA 2: MÓDULO SOCRÁTICO (DESCOBERTA GUIADA)
# ---------------------------------------------------------
with aba2:
    st.header("Descoberta Guiada (Método Socrático)")
    st.write("Responda às questões reflexivas para construir intuitivamente o conceito de variação exponencial.")
    
    st.subheader("Cenário: A Biologia em Menongue")
    st.write("Imagine uma cultura de bactérias em laboratório que **dobra de população a cada hora**. No momento inicial ($t = 0$), há exatamente **100 bactérias**.")
    
    q1 = st.radio("Quanto haverá após 1 hora ($t=1$) e após 2 horas ($t=2$)?", 
                  ["a) 100 e 200 bactérias", "b) 200 e 300 bactérias", "c) 200 e 400 bactérias", "d) 200 e 800 bactérias"])
    
    if st.button("Verificar Raciocínio (Q1)"):
        if "c)" in q1:
            st.success("✨ **Exato!** Em $t=1$, temos $100 \\times 2 = 200$. Em $t=2$, a quantidade anterior dobra: $200 \\times 2 = 400$ (ou $100 \\times 2^2$).")
        else:
            st.info("💡 **Pense socrático:** Cuidado com o crescimento linear! Dobrar significa multiplicar o valor anterior por 2, e não somar uma quantidade fixa.")

    st.markdown("---")
    st.subheader("Reflexão sobre a Base")
    q2 = st.selectbox("O que acontece com o gráfico se a base $b$ for menor que 1 (exemplo: $b = 0,5$)?",
                      ["Selecione uma resposta...", "O gráfico sobe mais rápido", "A quantidade diminui progressivamente (decaimento)", "O gráfico vira uma reta horizontal"])
    
    if q2 == "A quantidade diminui progressivamente (decaimento)":
        st.success("🎉 **Excelente constatação!** Quando $0 < b < 1$, multiplicar repetidamente por uma fração reduz o valor inicial. É o decaimento exponencial!")

# ---------------------------------------------------------
# ABA 3: DETETOR DE ERROS E DIAGNÓSTICO
# ---------------------------------------------------------
with aba3:
    st.header("Detetor de Erros Conceituais Típicos")
    st.write("Insira um cálculo para testar se a ferramenta identifica possíveis equívocos de raciocínio.")
    
    col_e1, col_e2 = st.columns(2)
    
    with col_e1:
        base_teste = st.number_input("Digite a Base (b):", value=2.0)
        exp_teste = st.number_input("Digite o Expoente (x):", value=3.0)
        resp_aluno = st.number_input("Qual é o resultado de b^x segundo o seu cálculo?", value=6.0)
        
    with col_e2:
        val_real = base_teste ** exp_teste
        if st.button("Diagnosticar Resposta"):
            if resp_aluno == val_real:
                st.success(f"✔️ **Correto!** ${base_teste}^{{{exp_teste}}} = {val_real}$.")
            elif resp_aluno == base_teste * exp_teste:
                st.error(f"❌ **Erro Típico de Multiplicação:** Você multiplicou a base pelo expoente ({base_teste} × {exp_teste} = {resp_aluno}).")
                st.warning("💡 **Orientação:** A potenciação representa multiplicações sucessivas da base por ela mesma! Exemplo: $2^3 = 2 \\times 2 \\times 2 = 8$.")
            else:
                st.info(f"💡 **Revisão:** O valor correto é ${base_teste}^{{{exp_teste}}} = {val_real}$. Reveja as propriedades das potências.")

# ---------------------------------------------------------
# ABA 4: TRADUTOR DA VIDA PRÁTICA (CONTEXTO MENONGUE)
# ---------------------------------------------------------
with aba4:
    st.header("Tradutor para a Vida Prática")
    st.write("Simulação de fenômenos reais do município de Menongue e interpretação em linguagem corrente.")
    
    cenario = st.selectbox("Escolha um cenário prático:", 
                            ["Crescimento Populacional Urbano", "Investimento / Juros Compostos"])
    
    if cenario == "Crescimento Populacional Urbano":
        p0 = st.number_input("População inicial de um bairro (P0):", value=5000)
        taxa = st.slider("Taxa de crescimento anual (%):", min_value=1.0, max_value=10.0, value=3.0)
        anos = st.slider("Anos decorridos (t):", min_value=1, max_value=20, value=5)
        
        p_final = p0 * ((1 + taxa/100) ** anos)
        
        st.metric(label="População Estimada", value=f"{int(p_final):,} habitantes".replace(",", " "))
        st.caption(f"**Tradução Prática:** Partindo de {p0} habitantes, com um crescimento constante de {taxa}% ao ano, o bairro terá aproximadamente {int(p_final)} pessoas após {anos} anos. A curva mostra o efeito acelerado do crescimento populacional.")

# ---------------------------------------------------------
# ABA 5: RESOLVEDOR ASSISTIDO ("TRAZ O TEU EXERCÍCIO")
# ---------------------------------------------------------
with aba5:
    st.header("Resolvedor Assistido: Traz o Teu Exercício")
    st.write("Insira a função do exercício que trouxe da aula para obter a resolução explicada passo a passo.")
    
    col_a, col_b = st.columns(2)
    with col_a:
        a_ex = st.number_input("Valor de a (ex: f(x) = a * b^x):", value=3.0, key="a_ex")
    with col_b:
        b_ex = st.number_input("Valor de b (base):", value=2.0, key="b_ex")
        
    st.subheader("Passo a Passo da Resolução:")
    st.write(f"1. **Identificação do Modelo:** $f(x) = {a_ex} \\cdot ({b_ex})^x$")
    st.write(f"2. **Ponto Interseção Y:** Quando $x = 0$, $f(0) = {a_ex} \\cdot ({b_ex})^0 = {a_ex} \\cdot 1 = {a_ex}$. Ponto: **$(0, {a_ex})$**.")
    st.write(f"3. **Comportamento Gráfico:** Como a base $b = {b_ex} > 1$, a função é estritamente **crescente**.")
    
    # Tabela de valores gerada automaticamente
    x_vals = [-2, -1, 0, 1, 2, 3]
    y_vals = [a_ex * (b_ex ** xv) for xv in x_vals]
    df_tabela = pd.DataFrame({"x": x_vals, "f(x)": y_vals})
    
    st.write("4. **Tabela de Valores Notáveis:**")
    st.dataframe(df_tabela.T)
