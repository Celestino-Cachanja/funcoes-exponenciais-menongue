import streamlit as st
import numpy as np
import math
import plotly.graph_objects as go
import pandas as pd

# Configuração da página
st.set_page_config(
    page_title="Funções Exponenciais - Menongue",
    page_icon="📈",
    layout="wide"
)

# Título Principal e Autoria
st.title("📈 Protótipo Didático: Estudo das Funções Exponenciais")
st.caption("Ferramenta universal de aprendizagem criada por Celestino Calueio | Menongue, Angola")

# Navegação por Abas
aba1, aba2, aba3, aba4, aba5 = st.tabs([
    "📊 1. Laboratório Gráfico", 
    "❓ 2. Tutor Socrático (Pistas)", 
    "🔍 3. Detetor de Erros", 
    "🌍 4. Vida Prática (Menongue)", 
    "✏️ 5. Resolvedor Completo (Tabela & Gráfico)"
])

# ---------------------------------------------------------
# ABA 1: LABORATÓRIO GRÁFICO DINÂMICO
# ---------------------------------------------------------
with aba1:
    st.header("Laboratório Dinâmico: $f(x) = a \\cdot b^{x - c} + d$")
    st.write("Altere os parâmetros da função e observe o comportamento em tempo real.")
    
    col_ctrl, col_graph = st.columns(2)
    
    with col_ctrl:
        a = st.number_input("Valor de a (escala):", value=1.0, step=0.5, key="lab_a")
        b = st.number_input("Base (b):", value=2.0, min_value=0.01, step=0.1, key="lab_b")
        c = st.number_input("Deslocamento horizontal (c em x-c):", value=1.0, step=0.5, key="lab_c")
        d = st.number_input("Deslocamento vertical / Assíntota (d):", value=0.0, step=0.5, key="lab_d")
        
        sinal_c = f"- {c}" if c >= 0 else f"+ {abs(c)}"
        sinal_d = f"+ {d}" if d > 0 else (f"- {abs(d)}" if d < 0 else "")
        st.info(f"**Função Atual:** $f(x) = {a} \\cdot ({b})^{{x {sinal_c}}} {sinal_d}$")
        
        st.markdown("---")
        st.subheader("🧮 Testar Variável Independente (x)")
        x_livre = st.number_input("Digite o valor de x:", value=3.0, step=0.5, key="x_livre_lab")
        
        y_resultado = a * (b ** (x_livre - c)) + d
        st.success(f"**Variável Dependente resultante $y = f({x_livre})$:** **{y_resultado:.4f}**")

    with col_graph:
        x_range = np.linspace(-4, 4, 300)
        y_range = a * (b ** (x_range - c)) + d
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_range, y=y_range, mode='lines', name='f(x)', line=dict(color='blue', width=3)))
        fig.add_trace(go.Scatter(x=[x_livre], y=[y_resultado], mode='markers+text', name=f'Ponto ({x_livre}, {y_resultado:.2f})', 
                                 marker=dict(color='red', size=12), text=[f"({x_livre}, {y_resultado:.2f})"], textposition="top center"))
        fig.add_hline(y=d, line_dash="dash", line_color="red", annotation_text=f"Assíntota y = {d}")
        fig.add_vline(x=0, line_color="black", line_width=1)
        fig.add_hline(y=0, line_color="black", line_width=1)
        
        fig.update_layout(
            title=f"Gráfico com destaque em x = {x_livre}",
            xaxis_title="Variável Independente (X)",
            yaxis_title="Variável Dependente (Y)",
            template="plotly_white",
            height=450
        )
        st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------
# ABA 2: TUTOR SOCRÁTICO COM DIÁLOGO E PISTAS
# ---------------------------------------------------------
with aba2:
    st.header("❓ Tutor Socrático Interativo")
    st.write("Coloque o seu exercício ou a sua dúvida. O Tutor Socrático não dá a resposta direta; ele guia o seu raciocínio através de pistas estratégicas!")
    
    duvida_aluno = st.text_input("Escreva aqui o teu exercício ou dúvida (ex: Como resolvo 2^(x-1) = 8?):", 
                                 value="Como calcular o valor de y quando x = 3 na função f(x) = 2^(x-1)?")
    
    if st.button("Pedir Pistas Socráticas 💡"):
        st.markdown("### 🔍 Guia Socrático de Resolução:")
        
        col_p1, col_p2, col_p3 = st.columns(3)
        
        with col_p1:
            st.info("💡 **Pista 1: Identificação**\n\nIdentifica primeiro quem é a **base** ($b$), quem é a **variável independente** ($x$) e se existe algum **deslocamento** no expoente. O que acontece com a base quando o expoente aumenta?")
            
        with col_p2:
            st.warning("🧩 **Pista 2: Substituição / Propriedade**\n\nSe pretendes encontrar a variável dependente ($y$), substitui o valor dado no lugar de $x$. Lembra-te: efetua primeiro a operação no expoente antes de calcular a potência!")
            
        with col_p3:
            st.success("🎯 **Pista 3: Verificação**\n\nApós encontrar o resultado, questiona-te: 'O valor obtido é condizente com a monotonia da função (crescente ou decrescente)?' Se a base $b > 1$, o resultado deve crescer conforme $x$ aumenta!")

# ---------------------------------------------------------
# ABA 3: DETETOR DE ERROS
# ---------------------------------------------------------
with aba3:
    st.header("Detetor de Erros Conceituais Típicos")
    st.write("Insira a base e o expoente para testar o seu cálculo.")
    
    col_e1, col_e2 = st.columns(2)
    
    with col_e1:
        base_teste = st.number_input("Digite qualquer Base (b):", value=2.0, key="base_det")
        exp_teste = st.number_input("Digite qualquer Expoente (x):", value=3.0, key="exp_det")
        resp_aluno = st.number_input("Qual é o resultado de b^x segundo o seu cálculo?", value=6.0, key="resp_det")
        
    with col_e2:
        val_real = base_teste ** exp_teste
        if st.button("Diagnosticar Resposta"):
            if abs(resp_aluno - val_real) < 0.0001:
                st.success(f"✔️ **Correto!** ${base_teste}^{{{exp_teste}}} = {val_real}$.")
            elif abs(resp_aluno - (base_teste * exp_teste)) < 0.0001:
                st.error(f"❌ **Erro Típico de Multiplicação:** Você multiplicou a base pelo expoente ({base_teste} × {exp_teste} = {resp_aluno}).")
                st.warning("💡 **Orientação:** A potenciação representa multiplicações sucessivas da base por ela mesma!")
            else:
                st.info(f"💡 **Revisão:** O valor correto é ${base_teste}^{{{exp_teste}}} = {val_real}$.")

# ---------------------------------------------------------
# ABA 4: VIDA PRÁTICA (MENONGUE)
# ---------------------------------------------------------
with aba4:
    st.header("Tradutor para a Vida Prática")
    st.write("Simulação de fenômenos reais do município de Menongue e interpretação em linguagem corrente.")
    
    cenario = st.selectbox("Escolha um cenário prático:", 
                            ["Crescimento Populacional Urbano", "Investimento / Juros Compostos"])
    
    if cenario == "Crescimento Populacional Urbano":
        p0 = st.number_input("População inicial de um bairro (P0):", value=5000)
        taxa = st.slider("Taxa de crescimento anual (%):", min_value=1.0, max_value=10.0, value=3.0)
        anos = st.number_input("Anos decorridos (tempo t):", min_value=1, max_value=50, value=5)
        
        p_final = p0 * ((1 + taxa/100) ** anos)
        
        st.metric(label="População Estimada", value=f"{int(p_final):,} habitantes".replace(",", " "))
        st.caption(f"**Tradução Prática:** Partindo de {p0} habitantes, com um crescimento constante de {taxa}% ao ano, o bairro terá aproximadamente {int(p_final)} pessoas após {anos} anos.")

# ---------------------------------------------------------
# ABA 5: RESOLVEDOR UNIVERSAL COM TABELA X/Y E GRÁFICO
# ---------------------------------------------------------
with aba5:
    st.header("✏️ Resolvedor Completo com Tabela de Variáveis e Gráfico")
    st.write("Insira os parâmetros da função para obter a resolução algébrica, a tabela de valores $x \\rightarrow y$ e a representação gráfica vinculada:")
    
    col_input, col_view = st.columns([1, 1])
    
    with col_input:
        st.subheader("1. Parâmetros da Função $f(x) = a \\cdot b^{x-c} + d$")
        a_ex = st.number_input("Coeficiente a (escala):", value=1.0, key="res_a")
        b_ex = st.number_input("Base b (>0 e ≠1):", value=2.0, min_value=0.01, key="res_b")
        c_ex = st.number_input("Deslocamento c (em x-c):", value=1.0, key="res_c")
        d_ex = st.number_input("Deslocamento d (vertical):", value=0.0, key="res_d")
        
        st.markdown("---")
        x_aluno = st.number_input("Digite o valor da Variável Independente (x):", value=3.0, step=0.5, key="x_res_tab")

    with col_view:
        # Cálculo do Ponto
        y_passo = a_ex * (b_ex ** (x_aluno - c_ex)) + d_ex
        
        sinal_c_ex = f"- {c_ex}" if c_ex >= 0 else f"+ {abs(c_ex)}"
        sinal_d_ex = f"+ {d_ex}" if d_ex > 0 else (f"- {abs(d_ex)}" if d_ex < 0 else "")
        
        st.subheader("2. Resolução Algébrica Passo a Passo:")
        st.write(f"• **Função:** $f(x) = {a_ex} \\cdot ({b_ex})^{{x {sinal_c_ex}}} {sinal_d_ex}$")
        st.latex(f"f({x_aluno}) = {a_ex} \\cdot ({b_ex})^{{{x_aluno} - {c_ex}}} + {d_ex} = {y_passo:.4f}")
        st.write(f"• **Par Ordenado resultante:** $(x, y) = ({x_aluno}, {y_passo:.2f})$")
        st.write(f"• **Assíntota Horizontal:** Reta $y = {d_ex}$")

    st.markdown("---")
    
    # SEÇÃO DA TABELA DE VARIÁVEIS E GRÁFICO VINCULADO
    col_tabela, col_grafico_vinc = st.columns(2)
    
    with col_tabela:
        st.subheader("📊 3. Tabela de Valores: Variável Independente (x) vs Dependente (y)")
        st.write("Tabela gerada para observar a variação de $y = f(x)$ em função de vários valores de $x$:")
        
        # Gerando a tabela de valores x e y
        x_valores = [-3.0, -2.0, -1.0, 0.0, 1.0, 2.0, 3.0, 4.0]
        y_valores = [a_ex * (b_ex ** (xv - c_ex)) + d_ex for xv in x_valores]
        
        df_tabela = pd.DataFrame({
            "Variável Indep. (x)": x_valores,
            "Variável Dep. y = f(x)": [round(yv, 4) for yv in y_valores]
        })
        
        st.dataframe(df_tabela, use_container_width=True)

    with col_grafico_vinc:
        st.subheader("📈 4. Representação Gráfica Vinculada")
        
        x_plot = np.linspace(-4, 5, 300)
        y_plot = a_ex * (b_ex ** (x_plot - c_ex)) + d_ex
        
        fig_vinc = go.Figure()
        fig_vinc.add_trace(go.Scatter(x=x_plot, y=y_plot, mode='lines', name='f(x)', line=dict(color='blue', width=3)))
        
        # Pontos da tabela destacados no gráfico
        fig_vinc.add_trace(go.Scatter(x=x_valores, y=y_valores, mode='markers', name='Pontos da Tabela', 
                                      marker=dict(color='orange', size=8)))
        
        # Ponto do aluno em destaque
        fig_vinc.add_trace(go.Scatter(x=[x_aluno], y=[y_passo], mode='markers+text', name='Ponto Escolhido', 
                                      marker=dict(color='red', size=14), text=[f"({x_aluno}, {y_passo:.2f})"], textposition="top center"))
        
        fig_vinc.add_hline(y=d_ex, line_dash="dash", line_color="red", annotation_text=f"Assíntota y = {d_ex}")
        
        fig_vinc.update_layout(
            title=f"Gráfico de f(x) vinculado à tabela",
            xaxis_title="x (Variável Independente)",
            yaxis_title="y (Variável Dependente)",
            template="plotly_white",
            height=380
        )
        st.plotly_chart(fig_vinc, use_container_width=True)
