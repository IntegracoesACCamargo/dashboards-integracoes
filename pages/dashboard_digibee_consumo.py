import math
import pandas as pd

# Parâmetros
valor_inicial = 10000
cdi_aa = 0.1288  # 12,88% ao ano
dias_uteis_ano = 252

# CDI diário
cdi_dia = (1 + cdi_aa)**(1/dias_uteis_ano) - 1

# Período (1 ano)
dias = dias_uteis_ano

# CDB 140% CDI com IR 20%
cdb_dia = cdi_dia * 1.40
cdb_rent = (1 + cdb_dia)**dias - 1
cdb_bruto = valor_inicial * (1 + cdb_rent)
cdb_rend = cdb_bruto - valor_inicial
cdb_liq = valor_inicial + cdb_rend * (1 - 0.20)

# LCA 95% CDI (isento IR)
lca_dia = cdi_dia * 0.95
lca_rent = (1 + lca_dia)**dias - 1
lca_liq = valor_inicial * (1 + lca_rent)

# Tesouro Prefixado (simulado 13,5% a.a.)
tesouro_aa = 0.135
tesouro_liq = valor_inicial * (1 + tesouro_aa) * 0.80 + valor_inicial * 0.20

# FIIs (10% a.a. isento IR)
fii_aa = 0.10
fii_liq = valor_inicial * (1 + fii_aa)

# Criar tabela
df = pd.DataFrame({
    "Investimento": ["CDB 140% CDI", "LCA 95% CDI", "Tesouro Prefixado 2026", "FIIs (média 10% a.a.)"],
    "Valor Líquido (R$)": [round(cdb_liq,2), round(lca_liq,2), round(tesouro_liq,2), round(fii_liq,2)]
})

df
 