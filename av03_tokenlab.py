# edson maciel 
# raul cz 
# gpt 4 : 0,28
# gpt 3.5: 0,17
# gemini flash: 0,12
# av03_tokenlab.py

print("============================================")
print("       TOKENLAB — Calculadora de Custo IA")
print("============================================\n")

texto = input("Digite o texto: ")
letras = len(texto)

tokens = len(texto) // 4
if tokens < 1:
    tokens = 1

custo_gpt4    = tokens * 0.28 / 1000
custo_gpt35   = tokens * 0.17 / 1000
custo_gemini  = tokens * 0.12 / 1000


custo_gpt4_100   = custo_gpt4   * 100
custo_gpt35_100  = custo_gpt35  * 100
custo_gemini_100 = custo_gemini * 100


custo_gpt4_1000   = custo_gpt4   * 1000
custo_gpt35_1000  = custo_gpt35  * 1000
custo_gemini_1000 = custo_gemini * 1000
if tokens <= 20:
   print("tamanho: curto")
elif tokens <= 100:
   print("tamanho: medío")
elif tokens > 100:
    print("tamanho: longo")

#VOLTORB USE SELFDESTRUCTION

if custo_gpt4 <= custo_gpt35 and custo_gpt4 <= custo_gemini:
    mais_barato = "GPT-4"
elif custo_gpt35 <= custo_gemini:
    mais_barato = "GPT-3.5"
else:
    mais_barato = "Gemini Flash"


gpt4_ctx = "✅ cabe" if tokens <= 8000 else "❌ não cabe"
gpt35_ctx = "✅ cabe" if tokens <= 4000 else "❌ não cabe"
gemini_ctx = "✅ cabe" if tokens <= 32000 else "❌ não cabe"

# SAÍDA FORMATADA
print(f"""============================================
       TOKENLAB — Calculadora de Custo IA
============================================

Texto analisado  : {texto}
Caracteres       : {letras}
Tokens estimados : {tokens}
Tamanho          : {"curto" if tokens <= 20 else "médio" if tokens <= 100 else "longo"}

--------------------------------------------
 CUSTO POR MODELO (1 chamada)
--------------------------------------------
  GPT-4        : R$ {custo_gpt4:.5f}
  GPT-3.5      : R$ {custo_gpt35:.5f}
  Gemini Flash : R$ {custo_gemini:.5f}

--------------------------------------------
 CUSTO PARA 100 CHAMADAS
--------------------------------------------
  GPT-4        : R$ {custo_gpt4_100:.2f}
  GPT-3.5      : R$ {custo_gpt35_100:.3f}
  Gemini Flash : R$ {custo_gemini_100:.3f}

--------------------------------------------
 CONTEXT WINDOW
--------------------------------------------
  GPT-4        : {gpt4_ctx}    ({tokens} / 8000 tokens)
  GPT-3.5      : {gpt35_ctx}    ({tokens} / 4000 tokens)
  Gemini Flash : {gemini_ctx}    ({tokens} / 32000 tokens)

--------------------------------------------
 RECOMENDAÇÃO
--------------------------------------------
  Modelo mais barato: {mais_barato}
============================================""")
# eu
# amo
# o 
# voltorb
# porque
# ele
# pode
# atacar
# usando 
# o
# movimento
# selfdestruction