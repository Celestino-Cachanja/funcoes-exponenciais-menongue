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

# Título Principal
st.title("📈 Protótipo Didático: Estudo das Funções Exponenciais")
st.caption("Ferramenta universal de aprendizagem criada por Celestino Calueio | II Ciclo do Ensino Secundário - Menongue, Angola")

# Navegação por Abas
aba1, aba2, aba3, aba4, aba5 = st.tabs([
    "📊 1. Laboratório Gráfico", 
    "❓ 2. Descoberta Socrática", 
    "🔍 3. Detetor de Erros", 
    "🌍 4. Vida Prática (Menongue)", 
    "✏️ 5. Resolvedor Universal de Exercícios"
])

# ---------------------------------------------------------
# ABA 1: LABORATÓRIO GRÁFICO DINÂMICO
# ---------------------------------------------------------
with aba1:
    st.header("Laboratório Dinâmico: $f(x) = a \\cdot b^{x - c} + d$")
    st.write("Altere os parâmetros da função e observe o comportamento em tempo real.")
    
    # CORREÇÃO AQUI: adicionado o número 2 dentro de st.columns(2)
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
        st.subheader("🧮 Testar um Expoente Específico (x)")
        x_livre = st.number_input("Digite o valor de x (expoente):", value=3.0, step=0.5, key="x_livre_lab")
        
        y_resultado = a * (b ** (x_livre - c)) + d
        st.success(f"**Resultado para $x = {x_livre}$:**")
        st.latex(f"f({x_livre}) = {a} \\cdot ({b})^{{{x_livre} - {c}}} + {d} = {y_resultado:.4f}")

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
            xaxis_title="Eixo X",
            yaxis_title="Eixo Y",
            template="plotly_white",
            height=450
        )
        st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------
# ABA 2: DESCOBERTA SOCRÁTICA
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
            st.info("💡 **Pense socrático:** Cuidado com o crescimento linear! Dobrar significa multiplicar o valor anterior por 2.")

    st.markdown("---")
    st.subheader("Reflexão sobre a Base")
    q2 = st.selectbox("O que acontece com o gráfico se a base $b$ for menor que 1 (exemplo: $b = 0,5$)?",
                      ["Selecione uma resposta...", "O gráfico sobe mais rápido", "A quantidade diminui progressivamente (decaimento)", "O gráfico vira uma reta horizontal"])
    
    if q2 == "A quantidade diminui progressivamente (decaimento)":
        st.success("🎉 **Excelente constatação!** Quando $0 < b < 1$, a multiplicação sucessiva reduz o valor inicial (decaimento exponencial).")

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
# ABA 5: RESOLVEDOR UNIVERSAL DE EXERCÍCIOS
# ---------------------------------------------------------
with aba5:
    st.header("✏️ Resolvedor Universal de Exercícios de Função Exponencial")
    st.write("Escolha o tipo de problema que deseja resolver:")
    
    tipo_exercicio = st.radio("Selecione o Tipo de Exercício:", [
        "1. Estudo Completo da Função & Calcular y para um x dado",
        "2. Resolver Equação Exponencial (Dado y, encontrar x usando Logaritmos)",
        "3. Determinar a Expressão Analítica f(x) = a * b^x dados 2 Pontos"
    ])
    
    st.markdown("---")
    
    # ---------------------------------------------------------
    # OPÇÃO 1: ESTUDO COMPLETO E CÁLCULO DE Y
    # ---------------------------------------------------------
    if "1." in tipo_exercicio:
        st.subheader("1. Estudo Completo de $f(x) = a \\cdot b^{x-c} + d$")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            a_ex = st.number_input("Valor de a:", value=1.0, key="u1_a")
        with col2:
            b_ex = st.number_input("Base b (>0 e ≠1):", value=2.0, min_value=0.01, key="u1_b")
        with col3:
            c_ex = st.number_input("Deslocamento c (em x-c):", value=1.0, key="u1_c")
        with col4:
            d_ex = st.number_input("Deslocamento d (vertical):", value=0.0, key="u1_d")
            
        x_calc = st.number_input("Digite o valor de x para calcular f(x):", value=3.0, key="u1_x")
        
        if st.button("Resolver e Analisar Função"):
            st.markdown("#### 📘 Resolução Explicada Passo a Passo:")
            
            # Modelo
            st.write(f"1. **Expressão da Função:** $f(x) = {a_ex} \\cdot ({b_ex})^{{x - {c_ex}}} + {d_ex}$")
            
            # Cálculo de f(x)
            y_val = a_ex * (b_ex ** (x_calc - c_ex)) + d_ex
            st.write(f"2. **Cálculo de $f({x_calc})$:**")
            st.latex(f"f({x_calc}) = {a_ex} \\cdot ({b_ex})^{{{x_calc} - {c_ex}}} + {d_ex} = {a_ex} \\cdot ({b_ex})^{{{x_calc - c_ex}}} + {d_ex} = {y_val:.4f}")
            
            # Propriedades da função
            st.write("3. **Propriedades Gerais da Função:**")
            st.write("   • **Domínio:** $D_f = \\mathbb{R}$ (Todos os números reais)")
            
            if a_ex > 0:
                st.write(f"   • **Contradomínio:** $D'_f = ]{d_ex}, +\\infty[$")
            else:
                st.write(f"   • **Contradomínio:** $D'_f = ]-\\infty, {d_ex}[$")
                
            st.write(f"   • **Assíntota Horizontal:** Reta de equação $y = {d_ex}$")
            
            monotonia = "Estritamente Crescente" if (b_ex > 1 and a_ex > 0) or (0 < b_ex < 1 and a_ex < 0) else "Estritamente Decrescente"
            st.write(f"   • **Monotonia:** {monotonia}")
            
            # Zeros da Função
            st.write("4. **Cálculo dos Zeros da Função ($f(x) = 0$):**")
            termo_zero = -d_ex / a_ex
            if termo_zero > 0 and b_ex != 1:
                x_zero = c_ex + math.log(termo_zero, b_ex)
                st.write(f"   • Existe zero da função em $x = {x_zero:.4f}$. Ponto: **$({x_zero:.4f}, 0)$**")
            else:
                st.write("   • **Não existem zeros reais** (o gráfico não cruza o eixo X porque a assíntota não permite).")

    # ---------------------------------------------------------
    # OPÇÃO 2: RESOLVER EQUAÇÃO EXPONENCIAL (ACHAR X DADO Y)
    # ---------------------------------------------------------
    elif "2." in tipo_exercicio:
        st.subheader("2. Resolver Equação Exponencial: Achar $x$ quando $f(x) = y$")
        st.write("Modelo: $a \\cdot b^{x-c} + d = y$")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            a_eq = st.number_input("Valor de a:", value=1.0, key="u2_a")
        with col2:
            b_eq = st.number_input("Base b:", value=2.0, min_value=0.01, key="u2_b")
        with col3:
            c_eq = st.number_input("Deslocamento c:", value=1.0, key="u2_c")
        with col4:
            d_eq = st.number_input("Deslocamento d:", value=3.0, key="u2_d")
            
        y_alvo = st.number_input("Digite o valor de y (resultado da função):", value=11.0, key="u2_y")
        
        if st.button("Resolver Equação Passo a Passo"):
            st.markdown("#### 📘 Passo a Passo da Resolução Algébrica:")
            
            st.write(f"**Equação Inicial:** ${a_eq} \\cdot ({b_eq})^{{x - {c_eq}}} + {d_eq} = {y_alvo}$")
            
            # Passo 1: Isolar o termo vertical d
            termo1 = y_alvo - d_eq
            st.write(f"1. **Isolar a parcela exponencial (subtrair $d$):**")
            st.latex(f"{a_eq} \\cdot ({b_eq})^{{x - {c_eq}}} = {y_alvo} - {d_eq} \\implies {a_eq} \\cdot ({b_eq})^{{x - {c_eq}}} = {termo1}")
            
            # Passo 2: Dividir por a
            termo2 = termo1 / a_eq
            st.write(f"2. **Dividir pelo coeficiente $a$:**")
            st.latex(f"({b_eq})^{{x - {c_eq}}} = \\frac{{{termo1}}}{{{a_eq}}} \\implies ({b_eq})^{{x - {c_eq}}} = {termo2}")
            
            # Passo 3: Aplicar Logaritmos
            if termo2 <= 0:
                st.error("❌ **Sem Solução Real:** O termo $(y - d)/a$ é menor ou igual a zero. Como a base elevada a qualquer expoente é sempre positiva, a equação não tem solução no conjunto dos números reais.")
            else:
                x_solucao = c_eq + math.log(termo2, b_eq)
                st.write(f"3. **Aplicar a Definição de Logaritmo ($\log_b$):**")
                st.latex(f"x - {c_eq} = \\log_{{{b_eq}}}({termo2})")
                st.latex(f"x = {c_eq} + \\log_{{{b_eq}}}({termo2}) \\implies \\mathbf{{x = {x_solucao:.4f}}}")
                st.success(f"🎉 **Conjunto Solução:** $S = \\{{{x_solucao:.4f}\\}}$")

    # ---------------------------------------------------------
    # OPÇÃO 3: DETERMINAR A FUNÇÃO DADOS 2 PONTOS
    # ---------------------------------------------------------
    elif "3." in tipo_exercicio:
        st.subheader("3. Determinar a Expressão $f(x) = a \\cdot b^x$ Conhecidos 2 Pontos")
        st.write("Insira as coordenadas dos dois pontos $(x_1, y_1)$ e $(x_2, y_2)$ pertencentes ao gráfico:")
        
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            st.markdown("**Ponto A (x1, y1):**")
            x1 = st.number_input("x1:", value=0.0, key="x1")
            y1 = st.number_input("y1:", value=3.0, key="y1")
        with col_p2:
            st.markdown("**Ponto B (x2, y2):**")
            x2 = st.number_input("x2:", value=2.0, key="x2")
            y2 = st.number_input("y2:", value=12.0, key="y2")
            
        if st.button("Determinar Expressão Analítica"):
            st.markdown("#### 📘 Resolução Passo a Passo:")
            
            if x1 == x2:
                st.error("❌ Os valores de $x_1$ e $x_2$ devem ser diferentes para definir uma função.")
            elif y1 <= 0 or y2 <= 0:
                st.error("❌ Numa função exponencial $f(x) = a \\cdot b^x$, os valores de $y$ devem ser estritamente positivos.")
            else:
                if x1 == 0:
                    a_calc = y1
                    b_calc = (y2 / a_calc) ** (1 / x2)
                    st.write(f"1. Como $x_1 = 0$, temos $f(0) = a \\cdot b^0 = a \\implies \\mathbf{{a = {a_calc}}}$.")
                    st.write(f"2. Substituindo o Ponto B $(x_2, y_2) = ({x2}, {y2})$ na equação:")
                    st.latex(f"{y2} = {a_calc} \\cdot b^{{{x2}}} \\implies b^{{{x2}}} = \\frac{{{y2}}}{{{a_calc}}} = {y2/a_calc}")
                    st.latex(f"b = ({y2/a_calc})^{{1/{x2}}} \\implies \\mathbf{{b = {b_calc:.4f}}}")
                else:
                    b_calc = (y2 / y1) ** (1 / (x2 - x1))
                    a_calc = y1 / (b_calc ** x1)
                    st.write(f"1. Montando o sistema de equações com os dois pontos:")
                    st.latex(f"\\begin{{cases}} {y1} = a \\cdot b^{{{x1}}} \\\\ {y2} = a \\cdot b^{{{x2}}} \\end{{cases}}")
                    st.write("2. Dividindo a segunda equação pela primeira para eliminar a variável $a$:")
                    st.latex(f"\\frac{{{y2}}}{{{y1}}} = \\frac{{a \\cdot b^{{{x2}}}}}{{a \\cdot b^{{{x1}}}}} \\implies {y2/y1:.4f} = b^{{{x2} - {x1}}}")
                    st.latex(f"b = ({y2/y1:.4f})^{{1/{x2-x1}}} \\implies \\mathbf{{b = {b_calc:.4f}}}")
                    st.write(f"3. Substituindo a base $b$ para determinar o valor inicial $a$:")
                    st.latex(f"a = \\frac{{{y1}}}{{({b_calc:.4f})^{{{x1}}}}} \\implies \\mathbf{{a = {a_calc:.4f}}}")
                
                st.success(f"🎉 **Expressão Analítica Encontrada:** $f(x) = {a_calc:.4f} \\cdot ({b_calc:.4f})^x$")
