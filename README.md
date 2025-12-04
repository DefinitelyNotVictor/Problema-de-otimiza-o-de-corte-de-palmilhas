## Plano de Corte de Palmilhas — Modelo de Programação Linear Inteira

Baseado no problema apresentado no artigo:
"Plano de corte de palmilhas na melhoria do desempenho produtivo: uma aplicação de programação linear inteira"
Publicado em 10/07/2019 no Brazilian Journal of Business
ISSN: 2596-1934

Este projeto aborda um problema de otimização de corte de chapas utilizado na produção de palmilhas. O objetivo é determinar o número mínimo de operações de corte necessárias para atender a demanda de palmilhas de diferentes tamanhos, respeitando as restrições da demanda e os padrões de corte possíveis.

## Dependências

O modelo utiliza Pyomo para a modelagem matemática e GLPK como solver padrão.

Instalação:
> ```bash
> pip install pyomo
> sudo apt-get install glpk-utils
> ```


## Descrição do Problema

O problema consiste em cortar chapas com padrões específicos para produzir palmilhas de diferentes tamanhos. Cada padrão de corte fornece quantidades específicas de palmilhas.

## Parâmetros

**a**: Matriz contendo o número de unidades de cada tamanho geradas por cada padrão de corte.

**b**: Vetor com a demanda de cada tamanho de palmilha.

**tamanhos_palmilha**: Lista com os diferentes tamanhos que precisam ser produzidos.

## Objetivo

Minimizar o número total de chapas (operações de corte) utilizadas, garantindo que a produção de cada tamanho de palmilha seja suficiente para atender a demanda.

## Restrições

A produção de cada tamanho deve ser ≥ demanda.

As variáveis de decisão (quantidade de cada padrão de corte utilizado) devem ser inteiras e não negativas.

## Como Funciona o Modelo
Modelagem com Pyomo

Código:
- Define variáveis de decisão x[j], que representam quantas vezes o padrão de corte j será utilizado.
- Define a função objetivo:
- Minimizar  Σ x[j]
- Adiciona restrições para garantir atendimento da demanda:
    - Σ a[i][j] * x[j]  ≥  b[i]

Resolução:
  O modelo é resolvido com o solver GLPK, que encontra o número mínimo de operações necessárias.

## Saída Esperada

A execução exibe:
- O número mínimo de operações de corte.
- A produção de cada tamanho.  
- A quantidade de vezes que cada padrão foi aplicado.

### Exemplo
Total Mínimo de chapas / operações de corte: 20
> ```bash
> Tamanho 30: 3000 pares produzidos (demanda: 3000)  
> Tamanho 33: 3000 pares produzidos (demanda: 3000)   
> Tamanho 35: 7600 pares produzidos (demanda: 7600)  
> Tamanho 37: 7400 pares produzidos (demanda: 7400)  
> Tamanho 39: 3000 pares produzidos (demanda: 3000)  
> ```

Sobre o plano de corte:  
Padrão J1: 3 vezes  
Padrão J2: 4 vezes

## Customização do Solver

O solver padrão é o GLPK, mas pode ser facilmente substituído por outros solvers como Gurobi, CPLEX, HiGHS, etc.
Basta alterar a linha correspondente no script Pyomo.

## Conclusão

O modelo fornece uma solução eficiente para problemas industriais de otimização de corte de materiais, minimizando custos e desperdícios ao atender demandas específicas de forma otimizada.
