import streamlit as st
import numpy as np
import math
import plotly.graph_objects as go
import pandas as pd

# Configuração da página para telemóveis e computadores
st.set_page_config(
    page_title="Funções Exponenciais - Menongue",
    page_icon="📈",
    layout="wide"
)

# Título Principal e Autoria
st.title("📈 Protótipo Didático: Estudo das Funções Exponenciais")
st.caption("Ferramenta universal de aprendizagem criada por Celestino Calueio | Menongue, Angola")

# REORGANIZAÇÃO DAS ABAS CONFORME SOLICITADO
aba1, aba2, aba3, aba4, aba5 = st.tabs([
    "❓ 1. Método Socrático (Chat Interativo)", 
    "🔍 2. Detetor de Erros (Diagnóstico Passo a Passo)", 
    "📊 3. Laboratório Gráfico", 
    "🌍 4. Vida Prática (Simulação & Taxa Anual)", 
    "✏️ 5. Resolvedor Completo (Tabela, Gráfico & Interpretação)"
])

# ---------------------------------------------------------
# ABA 1: MÉTODO SOCRÁTICO (CHAT INTERATIVO E CONTÍNUO)
# ---------------------------------------------------------
with aba1:
    st.header("❓ Tutor Socrático Interativo")
    st.write("Converse com o Tutor Socrático! Digite as tuas dúvidas ou passos do teu exercício. O tutor não dá a resposta direta; ele orienta o teu raciocínio com perguntas e pistas reflexivas.")
    
    if "mensagens_socraticas" not in st.session_state:
        st.session_state.mensagens_socraticas = [
            {"role": "assistant", "content": "Olá! Sou o teu Tutor Socrático de Matemática. Que exercício ou dúvida sobre funções exponenciais queres explorar hoje?"}
        ]
    
    if st.button("🧹 Reiniciar Conversa Socrática"):
        st.session_state.mensagens_socraticas = [
            {"role": "assistant", "content": "Conversa reiniciada! Qual é a tua nova questão?"}
        ]
        st.rerun()

    for msg in st.session_state.mensagens_socraticas:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    if prompt_aluno := st.chat_input("Escreve aqui a tua dúvida ou o teu raciocínio..."):
        st.session_state.mensagens_socraticas.append({"role": "user", "content": prompt_aluno})
        with st.chat_message("user"):
            st.write(prompt_aluno)

        with st.chat_message("assistant"):
            if "como" in prompt_aluno.lower() or "resolver" in prompt_aluno.lower() or "=" in prompt_aluno:
                resposta_tutor = (
                    "💡 **Reflexão Socrática:**\n\n"
                    "1. **Identifica os termos:** Na tua expressão, qual é a **base** ($b$) e qual é a **variável independente** ($x$)?\n"
                    "2. **Pense na operação:** Se tens uma igualdade exponencial, podemos igualar as bases ou aplicar logaritmos?\n"
                    "3. **Qual é o teu próximo passo?** Tenta aplicar uma destas propriedades e diz-me o que obtiveste!"
                )
            elif "não sei" in prompt_aluno.lower() or "ajuda" in prompt_aluno.lower():
                resposta_tutor = (
                    "💡 **Não te preocupes! Vamos por partes:**\n\n"
                    "Lembra-te de que uma potência representa multiplicações sucessivas da base.\n"
                    "Por exemplo: quanto é $2^3$? É $2 \\times 2 \\times 2 = 8$.\n"
                    "Com base nisso, o que acontece se o expoente for $(x - 1)$?"
                )
            else:
                resposta_tutor = (
                    "Muito bem! Estás a avançar no raciocínio. 👏\n\n"
                    "• **Pergunta para reflexão:** Se aumentares o valor de $x$, a variável dependente $y$ vai aumentar ou diminuir?\n"
                    " Dica: Observa se a base $b$ é maior do que 1!"
                )
            
            st.write(resposta_tutor)
            st.session_state.mensagens_socraticas.append({"role": "assistant", "content": resposta_tutor})

# ---------------------------------------------------------
# ABA 2: DETETOR DE ERROS (DIAGNÓSTICO PASSO A PASSO)
# ---------------------------------------------------------
with aba2:
    st.header("🔍 Detetor de Erros Conceituais Típicos")
    st.write("Insira os dados do teu cálculo para verificar onde pode estar o erro e aprender a forma correta passo a passo.")
    
    col_input_err, col_diag_err = st.columns(2)
    
    with col_input_err:
        st.subheader("1. Insira os Dados do Exercício:")
        b_err = st.number_input("Base da Função (b):", value=2.0, min_value=0.01, key="err_b")
        x_err = st.number_input("Expoente / Variável Independente (x):", value=3.0, key="err_x")
        a_err = st.number_input("Coeficiente de escala (a):", value=1.0, key="err_a")
        
        val_esperado_correto = a_err * (b_err ** x_err)
        resp_aluno_input = st.number_input("Qual foi o resultado que obtiveste?", value=6.0, key="err_resp")

    with col_diag_err:
        st.subheader("2. Diagnóstico Pedagógico do Erro:")
        
        if st.button("Diagnosticar Cálculo 🕵️‍♂️"):
            diferenca = abs(resp_aluno_input - val_esperado_correto)
            
            if diferenca < 0.0001:
                st.success(f"🎉 **Parabéns! O teu cálculo está 100% CORRETO.**\n\nResultado: ${a_err} \\cdot ({b_err})^{{{x_err}}} = {val_esperado_correto}$.")
            else:
                st.error("❌ **Detetámos um erro no teu cálculo! Veja onde errou:**")
                
                if abs(resp_aluno_input - (b_err * x_err)) < 0.0001:
                    st.warning("⚠️ **Localização do Erro:** Multiplicaste a base pelo expoente ($b \\times x$).")
                    st.info("💡 **Conceito Correto:** A potenciação $b^x$ NÃO é uma multiplicação simples! É a base multiplicada por ela mesma $x$ vezes.")
                elif abs(resp_aluno_input - ((a_err * b_err) ** x_err)) < 0.0001:
                    st.warning("⚠️ **Localização do Erro:** Multiplicaste o coeficiente $a$ pela base $b$ antes de elevar ao expoente $x$.")
                    st.info("💡 **Conceito Correto:** Na ordem das operações, a **potenciação tem prioridade** sobre a multiplicação por $a$!")
                else:
                    st.warning("⚠️ **Localização do Erro:** Erro no cálculo da potência ou na aplicação dos sinais.")
                    
                st.markdown("---")
                st.subheader("📘 Resolução Correta Passo a Passo:")
                st.write(f"1. **Identificar as operações:** $f({x_err}) = {a_err} \\cdot ({b_err})^{{{x_err}}}$")
                st.write(f"2. **Resolver primeiro a potência:** $({b_err})^{{{x_err}}} = {b_err ** x_err}$")
                st.write(f"3. **Multiplicar pelo coeficiente $a$:** ${a_err} \\cdot {b_err ** x_err} = \\mathbf{{{val_esperado_correto}}}$")

# ---------------------------------------------------------
# ABA 3: LABORATÓRIO GRÁFICO DINÂMICO
# ---------------------------------------------------------
with aba3:
    st.header("📊 Laboratório Dinâmico: $f(x) = a \\cdot b^{x - c} + d$")
    st.write("Altere os parâmetros da função e observe a transformação do gráfico em tempo real.")
    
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
        st.subheader("🧮 Testar Expoente Livre (x)")
        x_livre = st.number_input("Digite o valor de x (Variável Independente):", value=3.0, step=0.5, key="x_livre_lab")
        y_resultado = a * (b ** (x_livre - c)) + d
        st.success(f"**Variável Dependente resultante ($y$):** **{y_resultado:.4f}**")

    with col_graph:
        x_range = np.linspace(-4, 4, 300)
        y_range = a * (b ** (x_range - c)) + d
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_range, y=y_range, mode='lines', name='f(x)', line=dict(color='blue', width=3)))
        fig.add_trace(go.Scatter(x=[x_livre], y=[y_resultado], mode='markers+text', name=f'Ponto ({x_livre}, {y_resultado:.2f})', 
                                 marker=dict(color='red', size=12), text=[f"({x_livre}, {y_resultado:.2f})"], textposition="top center"))
        fig.add_hline(y=d, line_dash="dash", line_color="red", annotation_text=f"Assíntota y = {d}")
        
        fig.update_layout(
            title=f"Gráfico com destaque em x = {x_livre}",
            xaxis_title="Eixo X (Variável Independente)",
            yaxis_title="Eixo Y (Variável Dependente)",
            template="plotly_white",
            height=450
        )
        st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------
# ABA 4: VIDA PRÁTICA (SIMULAÇÃO & TAXA DE CRESCIMENTO ANUAL)
# ---------------------------------------------------------
with aba4:
    st.header("🌍 Tradutor para a Vida Prática (Menongue)")
    st.write("Simulação de fenômenos reais do município de Menongue com cálculo integrado da Taxa de Crescimento Anual.")
    
    cenario = st.selectbox("Escolha um cenário prático:", 
                            ["Crescimento Populacional Urbano (Menongue)", "Investimento / Juros Compostos"])
    
    st.markdown("---")
    
    if cenario == "Crescimento Populacional Urbano (Menongue)":
        col_in1, col_in2, col_in3 = st.columns(3)
        with col_in1:
            p0 = st.number_input("População Inicial (P0):", value=5000, min_value=1, step=100)
        with col_in2:
            taxa_input = st.number_input("Taxa de Crescimento Anual (%):", value=3.0, step=0.1)
        with col_in3:
            anos = st.number_input("Tempo decorrido em anos (t):", value=5, min_value=1, max_value=50, step=1)
            
        # Cálculos automáticos integrados
        taxa_decimal = taxa_input / 100.0
        fator_b = 1.0 + taxa_decimal
        p_final = p0 * (fator_b ** anos)
        aumento_abs = p_final - p0
        
        # Exibição das métricas integradas lado a lado
        m1, m2, m3, m4 = st.columns(4)
        m1.metric(label="População Estimada (Pt)", value=f"{int(p_final):,} hab.".replace(",", " "))
        m2.metric(label="Taxa Anual (r)", value=f"{taxa_input:.2f}%")
        m3.metric(label="Fator de Crescimento (b)", value=f"{fator_b:.4f}")
        m4.metric(label="Crescimento Absoluto", value=f"+{int(aumento_abs):,} hab.".replace(",", " "))
        
        st.markdown("---")
        
        # Gráfico da Simulação ao longo do tempo t
        t_range = np.linspace(0, anos, 100)
        p_range = p0 * (fator_b ** t_range)
        
        fig_sim = go.Figure()
        fig_sim.add_trace(go.Scatter(x=t_range, y=p_range, mode='lines', name='Evolução Populacional', line=dict(color='green', width=3)))
        fig_sim.add_trace(go.Scatter(x=[anos], y=[p_final], mode='markers+text', name='População Final',
                                     marker=dict(color='red', size=12), text=[f"({anos} anos, {int(p_final)} hab)"], textposition="top left"))
        fig_sim.update_layout(
            title=f"Simulação do Crescimento Populacional ao longo de {anos} anos",
            xaxis_title="Tempo t (Anos)",
            yaxis_title="População (Habitantes)",
            template="plotly_white",
            height=380
        )
        st.plotly_chart(fig_sim, use_container_width=True)
        
        st.info(
            f"💡 **Tradução Prática:** Partindo de **{p0:,} habitantes**, com uma taxa de crescimento de **{taxa_input:.2f}% ao ano** "
            f"(fator multiplicativo $b = {fator_b:.4f}$), o bairro em Menongue terá aproximadamente **{int(p_final):,} habitantes** "
            f"ao fim de **{anos} anos** (representando um aumento de **{int(aumento_abs):,} pessoas**)."
        ).replace(",", " ")

    else:
        col_in1, col_in2, col_in3 = st.columns(3)
        with col_in1:
            c0 = st.number_input("Capital Inicial (C0 em Kz):", value=100000, min_value=1000, step=10000)
        with col_in2:
            taxa_juros = st.number_input("Taxa de Juros Anual (%):", value=5.0, step=0.5)
        with col_in3:
            anos_inv = st.number_input("Tempo de Aplicação (t anos):", value=4, min_value=1, max_value=30, step=1)
            
        fator_inv = 1.0 + (taxa_juros / 100.0)
        montante = c0 * (fator_inv ** anos_inv)
        juros_gerados = montante - c0
        
        m1, m2, m3, m4 = st.columns(4)
        m1.metric(label="Montante Final (Kz)", value=f"{montante:,.2f} Kz".replace(",", " "))
        m2.metric(label="Taxa de Juros Anual", value=f"{taxa_juros:.2f}%")
        m3.metric(label="Fator Multiplicativo (b)", value=f"{fator_inv:.4f}")
        m4.metric(label="Juros Gerados", value=f"+{juros_gerados:,.2f} Kz".replace(",", " "))
        
        st.markdown("---")
        
        t_inv_range = np.linspace(0, anos_inv, 100)
        m_range = c0 * (fator_inv ** t_inv_range)
        
        fig_inv = go.Figure()
        fig_inv.add_trace(go.Scatter(x=t_inv_range, y=m_range, mode='lines', name='Montante (Kz)', line=dict(color='darkblue', width=3)))
        fig_inv.add_trace(go.Scatter(x=[anos_inv], y=[montante], mode='markers+text', name='Valor Final',
                                     marker=dict(color='red', size=12), text=[f"({anos_inv} anos, {montante:,.2f} Kz)"], textposition="top left"))
        fig_inv.update_layout(
            title=f"Evolução do Investimento ao longo de {anos_inv} anos",
            xaxis_title="Tempo t (Anos)",
            yaxis_title="Montante (Kz)",
            template="plotly_white",
            height=380
        )
        st.plotly_chart(fig_inv, use_container_width=True)
        
        st.info(
            f"💡 **Tradução Prática:** Aplicando **{c0:,.2f} Kz** a uma taxa de juros composta de **{taxa_juros:.2f}% ao ano** "
            f"(fator $b = {fator_inv:.4f}$), o valor acumulado após **{anos_inv} anos** será de **{montante:,.2f} Kz**, "
            f"gerando **{juros_gerados:,.2f} Kz** de rendimento."
        ).replace(",", " ")

# ---------------------------------------------------------
# ABA 5: RESOLVEDOR COMPLETO
# ---------------------------------------------------------
with aba5:
    st.header("✏️ Resolvedor Completo (Tabela, Gráfico & Explicação Pedagógica)")
    st.write("Insira os parâmetros da função para obter a resolução algébrica, a tabela de variáveis e a interpretação completa dos elementos gráficos:")
    
    col_input, col_view = st.columns(2)
    
    with col_input:
        st.subheader("1. Parâmetros da Função $f(x) = a \\cdot b^{x-c} + d$")
        a_ex = st.number_input("Coeficiente a:", value=1.0, key="res_a")
        b_ex = st.number_input("Base b (>0 e ≠1):", value=2.0, min_value=0.01, key="res_b")
        c_ex = st.number_input("Deslocamento c:", value=1.0, key="res_c")
        d_ex = st.number_input("Deslocamento d (Assíntota):", value=0.0, key="res_d")
        
        st.markdown("---")
        x_aluno = st.number_input("Digite o valor de x (Variável Independente):", value=3.0, step=0.5, key="x_res_tab")

    with col_view:
        y_passo = a_ex * (b_ex ** (x_aluno - c_ex)) + d_ex
        sinal_c_ex = f"- {c_ex}" if c_ex >= 0 else f"+ {abs(c_ex)}"
        sinal_d_ex = f"+ {d_ex}" if d_ex > 0 else (f"- {abs(d_ex)}" if d_ex < 0 else "")
        
        st.subheader("2. Resolução Algébrica passo a passo:")
        st.write(f"• **Função:** $f(x) = {a_ex} \\cdot ({b_ex})^{{x {sinal_c_ex}}} {sinal_d_ex}$")
        st.latex(f"f({x_aluno}) = {a_ex} \\cdot ({b_ex})^{{{x_aluno} - {c_ex}}} + {d_ex} = {y_passo:.4f}")
        st.write(f"• **Par Ordenado:** $(x, y) = ({x_aluno}, {y_passo:.2f})$")

    st.markdown("---")
    
    col_tabela, col_grafico_vinc = st.columns(2)
    
    with col_tabela:
        st.subheader("📊 3. Tabela de Valores ($x \\rightarrow y$)")
        x_valores = [-3.0, -2.0, -1.0, 0.0, 1.0, 2.0, 3.0, 4.0]
        y_valores = [a_ex * (b_ex ** (xv - c_ex)) + d_ex for xv in x_valores]
        
        df_tabela = pd.DataFrame({
            "Var. Independente (x)": x_valores,
            "Var. Dependente y = f(x)": [round(yv, 4) for yv in y_valores]
        })
        st.dataframe(df_tabela, use_container_width=True)

    with col_grafico_vinc:
        st.subheader("📈 4. Representação Gráfica Vinculada")
        x_plot = np.linspace(-4, 5, 300)
        y_plot = a_ex * (b_ex ** (x_plot - c_ex)) + d_ex
        
        fig_vinc = go.Figure()
        fig_vinc.add_trace(go.Scatter(x=x_plot, y=y_plot, mode='lines', name='f(x)', line=dict(color='blue', width=3)))
        fig_vinc.add_trace(go.Scatter(x=x_valores, y=y_valores, mode='markers', name='Pontos da Tabela', marker=dict(color='orange', size=8)))
        fig_vinc.add_trace(go.Scatter(x=[x_aluno], y=[y_passo], mode='markers+text', name='Ponto Escolhido', marker=dict(color='red', size=14), text=[f"({x_aluno}, {y_passo:.2f})"], textposition="top center"))
        fig_vinc.add_hline(y=d_ex, line_dash="dash", line_color="red", annotation_text=f"Assíntota y = {d_ex}")
        
        fig_vinc.update_layout(template="plotly_white", height=380)
        st.plotly_chart(fig_vinc, use_container_width=True)

    st.markdown("---")
    st.subheader("🧠 5. Explicação Pedagógica dos Elementos Gráficos e Conceituais")
    
    col_exp1, col_exp2 = st.columns(2)
    
    with col_exp1:
        st.info(
            f"📈 **A Curva do Gráfico:** Representa o comportamento contínuo da função exponencial. "
            f"Como a base é $b = {b_ex}$, a curva apresenta um comportamento **{'crescente' if b_ex > 1 else 'decrescente'}**.\n\n"
            f"📍 **O Ponto Escolhido $({x_aluno}, {y_passo:.2f})$:** Mostra exatamente que, ao atribuir o valor ${x_aluno}$ à variável independente $x$, "
            f"obtemos o valor dependente $y = {y_passo:.2f}$."
        )
        
    with col_exp2:
        st.warning(
            f"🔴 **A Assíntota Horizontal ($y = {d_ex}$):** É uma reta limite horizontal da qual o gráfico se aproxima cada vez mais, "
            f"mas nunca a consegue tocar ou cruzar!\n\n"
            f"📋 **A Tabela de Valores:** Demonstra a variação discreta de $y$ à medida que $x$ varia uniformemente, "
            f"evidenciando a taxa de crescimento multiplicativo característica das funções exponenciais."
        )
