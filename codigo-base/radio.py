def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    registro = []
    for faixa in faixas:
        if faixas["codigo"] == codigo:
            registro.append(faixa)
        else:
            return None
    return registro
 
def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    for faixa in faixas:
        if faixas["tocada"] == False:
            soma = sum("minutos")
            return soma
        else:
            return "0"
    return len(faixas)

def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    registradas = []
    for titulo in faixas:
        texto = titulo.strip()
        if texto == "":
            return None, "vazio"
        try:
            texto == texto
        except ValueError:
            texto == faixas["titulo"]
            return "repetida"
        registradas.append(titulo)
        return "ok"
    return registradas




    
    
##return "pendente"


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#registro = []
    #for faixa in faixas:
        #if faixas["codigo"] == codigo:
            #registro.append(faixa)
        #else:
            #return None
    #return registro
# 2. Total após o primeiro envio e motivo:
#
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
# except ValueError:
            #texto == faixas["titulo"]
            #return "repetida"
