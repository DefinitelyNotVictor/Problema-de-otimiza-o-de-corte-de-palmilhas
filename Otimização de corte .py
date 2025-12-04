import pyomo.environ as pyo

a = [
    [5, 5, 5, 2, 4, 4, 1, 1, 1, 4, 5, 3, 0, 3, 0],
    [4, 4, 4, 5, 4, 4, 4, 3, 3, 3, 3, 3, 3, 0, 3],
    [5, 5, 3, 4, 4, 4, 5, 3, 3, 3, 5, 5, 5, 5, 4],
    [3, 0, 3, 5, 5, 4, 5, 5, 4, 4, 5, 5, 5, 5, 4],
    [0, 3, 2, 1, 0, 1, 2, 4, 5, 3, 0, 1, 2, 2, 4]
]

b = [3000, 3000, 7600, 7400, 3000] # Demanda por tamanho (restrição)
tamanhos_palmilha = [30, 33, 35, 37, 39]

modelo = pyo.ConcreteModel()

modelo.I = range(len(b))
modelo.J = range(len(a[0]))
modelo.x = pyo.Var(modelo.J, within=pyo.NonNegativeIntegers)

# ================================ Parâmetros ================================

modelo.a = pyo.Param(modelo.I, modelo.J, initialize=lambda mod, i, j: a[i][j])
modelo.b = pyo.Param(modelo.I, initialize=lambda mod, i: b[i])

# ================================ Função objetivo ================================

def regra_objetivo(mod):
    return sum(mod.x[j] for j in mod.J)

modelo.objetivo = pyo.Objective(rule=regra_objetivo, sense=pyo.minimize)

# ================================ Restrição ================================

def regra_restricao(mod, i):
    return sum(mod.a[i, j] * mod.x[j] for j in mod.J) >= mod.b[i]

modelo.restr = pyo.Constraint(modelo.I, rule=regra_restricao)

# ================================ Solução ================================
solver = pyo.SolverFactory('glpk') 
res = solver.solve(modelo, tee=False) 

# Otimização
if str(res.solver.termination_condition) == "optimal":
    
    total_operacoes = pyo.value(modelo.objetivo)
    print(f" Total Mínimo de chapas / operações de corte: {total_operacoes:.0f}")    
    for i in modelo.I:
        # A produção total de palmilhas para o tamanho 'i' é a soma da produção de cada padrão de corte 'j' multiplicado pelo uso 'x[j]' (mas confere a lógica aki pq ta tarde e meu cérebro ta derretendo)
        producao_total = sum(
            pyo.value(modelo.a[i, j]) * pyo.value(modelo.x[j]) 
            for j in modelo.J
        )
        tamanho = tamanhos_palmilha[i]
        demanda = pyo.value(modelo.b[i])
        
        print(f"Tamanho {tamanho}: {producao_total:.0f} pares produzidos (demanda: {demanda:.0f})")

    print("Sobre o plano de corte ")
    for j in modelo.J:
        uso_padrao = pyo.value(modelo.x[j])
        if uso_padrao > 0:
            print(f"Padrão J{j+1}: {uso_padrao:.0f} vezes")
else:
    print(f"Status da Solução: {res.solver.termination_condition}")
    print("Não foi possível encontrar uma solução ótima.")