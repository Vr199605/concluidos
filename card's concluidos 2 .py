import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# --- CONFIGURAÇÕES ---
st.set_page_config(page_title="Dashboard de Metas", layout="wide", page_icon="📊")

URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSlQ9u5x09qR0dAKJsMC-fXTvJWRWPzMrXpaGaojOPblRrJYbx4Q-xalzh2hmf2WtwHRoLVIBOdL_HC/pub?output=csv"

# --- METAS E MAPEAMENTOS ---
NOME_MAPPING = {
    'Werbet': 'Werbet', 'Werker Alencar': 'Werbet', 'Werbet Alencar': 'Werbet',
    'Pamela': 'Pamela', 'Pamela Crédita': 'Pamela', 'Pamela Cri': 'Pamela', 'Pamela Cristina': 'Pamela',
    'Ana Clara': 'Ana Clara', 'Ana Clara Souza': 'Ana Clara',
    'Danilo': 'Danilo', 'Danilo Neder': 'Danilo',
    'Natalie': 'Natalie', 'Natalie Lopes': 'Natalie',
    'Andressa': 'Andressa',
    'Rafael': 'Rafael', 'Rafael Miguel': 'Rafael',
    'Thaís': 'Thaís', 'Thais Mendonca': 'Thaís', 'Thais': 'Thaís', 'Thaki': 'Thaís'
}

META_1 = ["Andressa", "Thaís", "Rafael"]
META_2 = ["Danilo", "Natalie", "Pamela", "Ana Clara", "Werbet"]

DIAS_UTEIS_POR_MES = {
    "Janeiro": 22, "Fevereiro": 20, "Março": 21, "Abril": 22,
    "Maio": 22, "Junho": 21, "Julho": 23, "Agosto": 21,
    "Setembro": 22, "Outubro": 23, "Novembro": 21, "Dezembro": 22
}

META_MENSAL_POR_COMERCIAL = {
    "Janeiro": { "Andressa": 22, "Rafael": 22, "Thaís": 22, "Ana Clara": 44, "Danilo": 44, "Pamela": 44, "Natalie": 44, "Werbet": 44 },
    "Fevereiro": { "Andressa": 20, "Rafael": 20, "Thaís": 20, "Ana Clara": 40, "Danilo": 40, "Pamela": 40, "Natalie": 40, "Werbet": 40 },
    "Março": { "Andressa": 21, "Rafael": 21, "Thaís": 21, "Ana Clara": 42, "Danilo": 42, "Pamela": 42, "Natalie": 42, "Werbet": 42 },
    "Abril": { "Andressa": 22, "Rafael": 22, "Thaís": 22, "Ana Clara": 44, "Danilo": 44, "Pamela": 44, "Natalie": 44, "Werbet": 44 },
    "Maio": { "Andressa": 22, "Rafael": 22, "Thaís": 22, "Ana Clara": 44, "Danilo": 44, "Pamela": 44, "Natalie": 44, "Werbet": 44 },
    "Junho": { "Andressa": 21, "Rafael": 21, "Thaís": 21, "Ana Clara": 42, "Danilo": 42, "Pamela": 42, "Natalie": 42, "Werbet": 42 },
    "Julho": { "Andressa": 23, "Rafael": 23, "Thaís": 23, "Ana Clara": 46, "Danilo": 46, "Pamela": 46, "Natalie": 46, "Werbet": 46 },
    "Agosto": { "Andressa": 21, "Rafael": 21, "Thaís": 21, "Ana Clara": 42, "Danilo": 42, "Pamela": 42, "Natalie": 42, "Werbet": 42 },
    "Setembro": { "Andressa": 22, "Rafael": 22, "Thaís": 22, "Ana Clara": 44, "Danilo": 44, "Pamela": 44, "Natalie": 44, "Werbet": 44 },
    "Outubro": { "Andressa": 23, "Rafael": 23, "Thaís": 23, "Ana Clara": 46, "Danilo": 46, "Pamela": 46, "Natalie": 46, "Werbet": 46 },
    "Novembro": { "Andressa": 21, "Rafael": 21, "Thaís": 21, "Ana Clara": 42, "Danilo": 42, "Pamela": 42, "Natalie": 42, "Werbet": 42 },
    "Dezembro": { "Andressa": 22, "Rafael": 22, "Thaís": 22, "Ana Clara": 44, "Danilo": 44, "Pamela": 44, "Natalie": 44, "Werbet": 44 }
}

META_TOTAL_POR_MES = {
    "Janeiro": 66, "Fevereiro": 60, "Março": 63, "Abril": 66, "Maio": 66,
    "Junho": 63, "Julho": 69, "Agosto": 63, "Setembro": 66, "Outubro": 69,
    "Novembro": 63, "Dezembro": 66
}

# --- FUNÇÃO PARA CARREGAR DADOS ---
@st.cache_data
def load_data():
    df = pd.read_csv(URL)
    df['Data de Conclusão'] = pd.to_datetime(df['Data de Conclusão'], dayfirst=True, errors='coerce')
    df.dropna(subset=['Data de Conclusão'], inplace=True)
    df['Ano'] = df['Data de Conclusão'].dt.year
    df['Mês'] = df['Data de Conclusão'].dt.strftime('%B')

    meses_trad = {
        'January': 'Janeiro', 'February': 'Fevereiro', 'March': 'Março', 'April': 'Abril',
        'May': 'Maio', 'June': 'Junho', 'July': 'Julho', 'August': 'Agosto', 'September': 'Setembro',
        'October': 'Outubro', 'November': 'Novembro', 'December': 'Dezembro'
    }
    df['Mês'] = df['Mês'].map(meses_trad).fillna(df['Mês'])
    
    df['Comercial_Padronizado'] = df['Comercial/Capitão']
    for nome_ori, nome_pad in NOME_MAPPING.items():
        df.loc[df['Comercial/Capitão'].str.contains(nome_ori, case=False, na=False), 'Comercial_Padronizado'] = nome_pad
    return df

df = load_data()

# --- ESTILOS CSS ---
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem !important;
        color: #2E86AB !important;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem !important;
        color: #2E86AB !important;
        border-bottom: 2px solid #2E86AB;
        padding-bottom: 0.5rem;
        margin-top: 2rem;
    }
    .metric-card {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .success-text {
        color: #28a745;
        font-weight: bold;
    }
    .danger-text {
        color: #dc3545;
        font-weight: bold;
    }
    .stDataFrame {
        border-radius: 10px;
        overflow: hidden;
    }
    .consolidated-table {
        background-color: #e8f4f8;
        border-radius: 10px;
        padding: 15px;
        margin-top: 20px;
    }
</style>
""", unsafe_allow_html=True)

# --- TÍTULO ---
st.markdown("<h1 class='main-header'>📊 Dashboard de Performance Comercial</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#6c757d;'>Acompanhamento de metas e performance da equipe comercial</p>", unsafe_allow_html=True)
st.markdown("---")

# --- FILTROS ---
st.markdown("### 🔍 Filtros")
col1, col2, col3 = st.columns([1, 1, 2])
anos = sorted(df['Ano'].unique())
meses = sorted(df['Mês'].unique())

# Remover junho da lista de meses disponíveis
meses_disponiveis = [mes for mes in meses if mes != "Junho"]

ano_sel = col1.selectbox("**Ano**", anos, key="ano_filter")
mes_sel = col2.multiselect("**Mês**", meses_disponiveis, default=meses_disponiveis, key="mes_filter")
comercial_sel = col3.selectbox("**Comercial**", ["Todos"] + sorted(df['Comercial_Padronizado'].unique()), key="comercial_filter")

# --- FILTRANDO POR MÊS E ANO ---
df_filtered = df[(df['Ano'] == ano_sel) & (df['Mês'].isin(mes_sel))]

# --- CALCULAR DIAS ÚTEIS DO PERÍODO ---
qtd_dias_uteis = 0
for mes in mes_sel:
    if mes in DIAS_UTEIS_POR_MES:
        qtd_dias_uteis += DIAS_UTEIS_POR_MES[mes]

if qtd_dias_uteis > 0:
    st.info(f"**📅 Dias úteis no período selecionado: {qtd_dias_uteis}**")
else:
    st.warning("⚠️ Nenhum dado encontrado para o período selecionado")

# --- FILTRO POR INTERVALO DE DATAS ---
if not df_filtered.empty:
    min_date = df_filtered['Data de Conclusão'].min()
    max_date = df_filtered['Data de Conclusão'].max()

    date_range = st.date_input("**Intervalo de datas:**", value=(min_date, max_date), 
                             min_value=min_date, max_value=max_date, key="date_filter")

    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
        df_filtered = df_filtered[
            (df_filtered['Data de Conclusão'] >= pd.to_datetime(start_date)) &
            (df_filtered['Data de Conclusão'] <= pd.to_datetime(end_date))
        ]

# --- FILTRAR POR COMERCIAL ESPECÍFICO ---
if comercial_sel != "Todos":
    df_filtered = df_filtered[df_filtered['Comercial_Padronizado'] == comercial_sel]

# --- FUNÇÕES DE META ---
def meta_diaria(nome):
    if nome in META_1:
        return 1
    elif nome in META_2:
        return 2
    else:
        return 0

def meta_mensal(nome, meses_selecionados):
    total_meta = 0
    
    for mes in meses_selecionados:
        if mes in META_MENSAL_POR_COMERCIAL and nome in META_MENSAL_POR_COMERCIAL[mes]:
            total_meta += META_MENSAL_POR_COMERCIAL[mes][nome]
        else:
            # Fallback: calcular baseado em dias úteis se não encontrar no dicionário
            if mes in DIAS_UTEIS_POR_MES:
                dias_uteis = DIAS_UTEIS_POR_MES[mes]
                if nome in META_1:
                    total_meta += dias_uteis
                elif nome in META_2:
                    total_meta += dias_uteis * 2
    
    return total_meta

def meta_total_mensal(meses_selecionados):
    total_meta = 0
    for mes in meses_selecionados:
        if mes in META_TOTAL_POR_MES:
            total_meta += META_TOTAL_POR_MES[mes]
    return total_meta

# --- RESUMO DAS METAS ---
if not df_filtered.empty:
    st.markdown("---")
    st.markdown("<h2 class='sub-header'>📈 Resumo Geral</h2>", unsafe_allow_html=True)
    
    # Calcular totais
    total_meta = meta_total_mensal(mes_sel)
    total_realizado = df_filtered.shape[0]
    percentual_atingido = (total_realizado / total_meta * 100) if total_meta > 0 else 0
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.metric("Meta Total", f"{total_meta:.0f}")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.metric("Realizado", f"{total_realizado:.0f}")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.metric("Atingimento", f"{percentual_atingido:.1f}%")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col4:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.metric("Dias Úteis", f"{qtd_dias_uteis}")
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Gráfico de pizza simplificado
    fig_pizza = px.pie(
        values=[total_realizado, max(0, total_meta - total_realizado)],
        names=['Atingido', 'Restante'],
        title="Status da Meta Geral",
        color_discrete_sequence=['#28a745', '#dc3545'],
        hole=0.4
    )
    fig_pizza.update_traces(textinfo='percent+label', textfont_size=14)
    fig_pizza.update_layout(showlegend=False, height=300)
    
    st.plotly_chart(fig_pizza, use_container_width=True)

# --- DESEMPENHO POR COMERCIAL (PERÍODO SELECIONADO) ---
if not df_filtered.empty:
    st.markdown("---")
    st.markdown("<h2 class='sub-header'>👥 Desempenho por Comercial - Período Selecionado</h2>", unsafe_allow_html=True)
    
    # Agrupar dados por comercial padronizado
    desempenho_comerciais = df_filtered.groupby('Comercial_Padronizado').size().reset_index(name='Realizado')
    desempenho_comerciais['Meta'] = desempenho_comerciais['Comercial_Padronizado'].apply(lambda x: meta_mensal(x, mes_sel))
    desempenho_comerciais['Atingimento'] = (desempenho_comerciais['Realizado'] / desempenho_comerciais['Meta'] * 100).round(1)
    desempenho_comerciais['Status'] = desempenho_comerciais.apply(
        lambda x: '✅' if x['Realizado'] >= x['Meta'] else '❌', axis=1
    )
    
    # Ordenar por realizado
    desempenho_comerciais = desempenho_comerciais.sort_values('Realizado', ascending=False)
    
    # Gráfico de barras
    fig = px.bar(
        desempenho_comerciais,
        x='Comercial_Padronizado',
        y='Realizado',
        color='Status',
        text='Realizado',
        title='Produtos Vendidos por Comercial - Período Selecionado',
        color_discrete_map={'✅': '#28a745', '❌': '#dc3545'}
    )
    
    # Adicionar linha de meta
    for i, row in desempenho_comerciais.iterrows():
        fig.add_shape(
            type="line",
            x0=i-0.4,
            y0=row['Meta'],
            x1=i+0.4,
            y1=row['Meta'],
            line=dict(color="orange", width=3, dash="dash"),
        )
        # Adicionar texto da meta
        fig.add_annotation(
            x=i,
            y=row['Meta'] + (row['Meta'] * 0.05),
            text=f"Meta: {row['Meta']}",
            showarrow=False,
            font=dict(size=10, color="orange")
        )
    
    fig.update_traces(textposition='outside')
    fig.update_layout(
        xaxis_title="Comercial",
        yaxis_title="Quantidade",
        showlegend=False,
        height=400,
        xaxis_tickangle=-45
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Tabela simplificada e bem formatada
    st.markdown("**📋 Detalhamento por Comercial - Período Selecionado**")
    
    tabela_display = desempenho_comerciais[['Comercial_Padronizado', 'Realizado', 'Meta', 'Atingimento', 'Status']].copy()
    tabela_display['Atingimento'] = tabela_display['Atingimento'].apply(lambda x: f"{x:.1f}%" if pd.notna(x) else "0%")
    tabela_display.columns = ['Comercial', 'Realizado', 'Meta', 'Atingimento', 'Status']
    
    # Aplicar cores à tabela
    def colorize_status(val):
        if val == '✅':
            return 'background-color: #d4edda; color: #155724; font-weight: bold;'
        else:
            return 'background-color: #f8d7da; color: #721c24; font-weight: bold;'
    
    def colorize_atingimento(val):
        try:
            percent = float(val.replace('%', ''))
            if percent >= 100:
                return 'background-color: #d4edda; color: #155724; font-weight: bold;'
            elif percent >= 80:
                return 'background-color: #fff3cd; color: #856404; font-weight: bold;'
            else:
                return 'background-color: #f8d7da; color: #721c24; font-weight: bold;'
        except:
            return ''
    
    # Formatar a tabela
    styled_table = tabela_display.style\
        .map(colorize_status, subset=['Status'])\
        .map(colorize_atingimento, subset=['Atingimento'])\
        .format({'Realizado': '{:.0f}', 'Meta': '{:.0f}'})\
        .set_properties(**{
            'text-align': 'center',
            'border': '1px solid #dee2e6'
        })\
        .set_table_styles([{
            'selector': 'th',
            'props': [('background-color', '#2E86AB'), ('color', 'white'), ('text-align', 'center')]
        }])
    
    st.dataframe(styled_table, use_container_width=True, height=400)

# --- TABELA CONSOLIDADA ATÉ DEZEMBRO ---
st.markdown("---")
st.markdown("<h2 class='sub-header'>📊 Consolidado Anual até Dezembro</h2>", unsafe_allow_html=True)

# Filtrar dados até dezembro do ano atual
ano_atual = pd.Timestamp.now().year
meses_ate_dezembro = [mes for mes in DIAS_UTEIS_POR_MES.keys()]

# Adicionar filtro para selecionar meses do segundo semestre
st.markdown("### 🔍 Filtro para Consolidado Anual")
segundo_semestre = ["Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
meses_consolidado = st.multiselect(
    "**Selecione os meses para o consolidado:**",
    options=segundo_semestre,
    default=segundo_semestre,
    key="consolidado_filter"
)

df_consolidado = df[df['Ano'] == ano_atual]
df_consolidado = df_consolidado[df_consolidado['Mês'].isin(meses_consolidado)]

if not df_consolidado.empty:
    # Calcular desempenho consolidado
    desempenho_consolidado = df_consolidado.groupby('Comercial_Padronizado').size().reset_index(name='Realizado')
    desempenho_consolidado['Meta'] = desempenho_consolidado['Comercial_Padronizado'].apply(lambda x: meta_mensal(x, meses_consolidado))
    desempenho_consolidado['Atingimento'] = (desempenho_consolidado['Realizado'] / desempenho_consolidado['Meta'] * 100).round(1)
    desempenho_consolidado['Status'] = desempenho_consolidado.apply(
        lambda x: '✅' if x['Realizado'] >= x['Meta'] else '❌', axis=1
    )
    
    # Ordenar por realizado
    desempenho_consolidado = desempenho_consolidado.sort_values('Realizado', ascending=False)
    
    # Calcular totais consolidados
    total_meta_consolidado = meta_total_mensal(meses_consolidado)
    total_realizado_consolidado = desempenho_consolidado['Realizado'].sum()
    percentual_consolidado = (total_realizado_consolidado / total_meta_consolidado * 100) if total_meta_consolidado > 0 else 0
    
    # Métricas consolidadas
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("<div class='metric-card' style='background-color: #e8f4f8;'>", unsafe_allow_html=True)
        st.metric("Meta Anual", f"{total_meta_consolidado:.0f}")
        st.markdown("</div>", unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='metric-card' style='background-color: #e8f4f8;'>", unsafe_allow_html=True)
        st.metric("Realizado Anual", f"{total_realizado_consolidado:.0f}")
        st.markdown("</div>", unsafe_allow_html=True)
    with col3:
        st.markdown("<div class='metric-card' style='background-color: #e8f4f8;'>", unsafe_allow_html=True)
        st.metric("Atingimento Anual", f"{percentual_consolidado:.1f}%")
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Tabela consolidada
    st.markdown("**📋 Desempenho Consolidado Anual**")
    
    tabela_consolidada = desempenho_consolidado[['Comercial_Padronizado', 'Realizado', 'Meta', 'Atingimento', 'Status']].copy()
    tabela_consolidada['Atingimento'] = tabela_consolidada['Atingimento'].apply(lambda x: f"{x:.1f}%" if pd.notna(x) else "0%")
    tabela_consolidada.columns = ['Comercial', 'Realizado', 'Meta', 'Atingimento', 'Status']
    
    # Formatar a tabela consolidada
    styled_table_consolidada = tabela_consolidada.style\
        .map(colorize_status, subset=['Status'])\
        .map(colorize_atingimento, subset=['Atingimento'])\
        .format({'Realizado': '{:.0f}', 'Meta': '{:.0f}'})\
        .set_properties(**{
            'text-align': 'center',
            'border': '1px solid #dee2e6',
            'background-color': '#f8f9fa'
        })\
        .set_table_styles([{
            'selector': 'th',
            'props': [('background-color', '#2E86AB'), ('color', 'white'), ('text-align', 'center')]
        }])
    
    st.dataframe(styled_table_consolidada, use_container_width=True, height=400)
    
    # Gráfico de comparação consolidada
    fig_consolidado = px.bar(
        desempenho_consolidado,
        x='Comercial_Padronizado',
        y='Realizado',
        color='Status',
        text='Realizado',
        title=f'Desempenho Consolidado - {", ".join(meses_consolidado)}',
        color_discrete_map={'✅': '#28a745', '❌': '#dc3545'}
    )
    
    # Adicionar linha de meta consolidada
    for i, row in desempenho_consolidado.iterrows():
        fig_consolidado.add_shape(
            type="line",
            x0=i-0.4,
            y0=row['Meta'],
            x1=i+0.4,
            y1=row['Meta'],
            line=dict(color="orange", width=3, dash="dash"),
        )
    
    fig_consolidado.update_traces(textposition='outside')
    fig_consolidado.update_layout(
        xaxis_title="Comercial",
        yaxis_title="Quantidade",
        showlegend=False,
        height=400,
        xaxis_tickangle=-45
    )
    
    st.plotly_chart(fig_consolidado, use_container_width=True)

# --- MENSAGEM PARA DADOS VAZIOS ---
else:
    st.markdown("---")
    st.warning("""
    ⚠️ **Nenhum dado disponível para os filtros selecionados**
    
    Tente:
    - Selecionar um período diferente
    - Verificar se há dados para o ano/mês escolhido
    - Alterar o comercial selecionado
    """)

# --- LEGENDA ---
st.markdown("---")
st.markdown("**📖 Legenda:**")
col1, col2 = st.columns(2)
with col1:
    st.markdown("- 🟢 **Verde**: Meta atingida ou superada")
    st.markdown("- ✅ **Check**: Meta diária/mensal cumprida")
with col2:
    st.markdown("- 🔴 **Vermelho**: Meta não atingida")
    st.markdown("- ❌ **X**: Meta diária/mensal não cumprida")

st.markdown("---")
st.caption("📊 Dashboard desenvolvido para acompanhamento de performance comercial • Última atualização: dados em tempo real")