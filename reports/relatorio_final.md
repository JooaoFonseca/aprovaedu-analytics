# Relatório Final — AprovaEdu Analytics

**Desafio:** Desafio Técnico de Analista de Dados (Logap I.T. Solutions)
**Base analisada:** `base_pre_vestibular_dicionario_amostras.xlsx`

## Nota metodológica

É interessante entender que a base fornecida rotula suas abas como `Amostra_*` e sua aba `Resumo` menciona um volume "completo" maior em algumas tabelas. Como este arquivo foi toda a base recebida para o desafio, tratei o volume disponível como o universo analítico desta entrega. `Professores`, `Ofertas_Curso`, `Aprovacoes` e `Simulados` estão completos; `Estudantes`, `Matriculas`, `Resultados_Sim`, `Aulas` e `Presencas_Aulas` têm 500 linhas cada. Essa limitação afeta principalmente o denominador da taxa de aprovação e o tamanho de algumas comparações — sinalizado pontualmente abaixo.

---

Foi feita uma leitura robusta e foram feitas as seguintes análises (segue documentação):

## 1. Qual foi a evolução da taxa de aprovação ao longo dos anos?

| Ano | Aprovados | Matriculados (base fornecida) | Taxa de aprovação |
|---|---|---|---|
| 2021 | 50 | 9 | 5,56 |
| 2022 | 53 | 15 | 3,53 |
| 2023 | 77 | 15 | 5,13 |
| 2024 | 79 | 12 | 6,58 |
| 2025 | 80 | 6 | 13,33 |

![Aprovações por ano e taxa de aprovação](fig_taxa_aprovacao.png)

*As barras mostram o número absoluto de aprovados a cada ano (eixo esquerdo) — uma linha de
crescimento clara e consistente. A linha vermelha mostra a taxa de aprovação calculada sobre as
matrículas disponíveis na base (eixo direito); ela oscila bastante e não segue o mesmo padrão de
crescimento suave das barras, justamente porque o denominador (matrículas por ano) é pequeno nesta
base.*

**Principais movimentos:** Após analisar dados de 2021 a 2025, o número absoluto de aprovados cresce de forma consistente — de 50 (2021) para 80 (2025), alta de 60% no período, com o salto mais expressivo e exponencial entre 2022 e 2023 (+45%).

---

## 2. Existe relação entre presença nas aulas e aprovação no vestibular?

| Grupo | Presença média | Presença mediana | Nº de alunos |
|---|---|---|---|
| Aprovados | **80,2%** | 80,1% | 18 |
| Não aprovados | 75,7% | 76,9% | 29 |

**Leitura:** Sim, existe total relação, alunos aprovados têm, em média, ~4,5 pontos percentuais a mais de presença nas aulas do que os não aprovados — direção consistente com a hipótese de associação positiva entre frequência e aprovação. A comparação envolve 47 alunos no total.

---

## 3. Quais cursos ou matérias parecem apresentar melhor desempenho?

**Nota de diagnóstico de entrada** (cobertura completa — 36 a 56 alunos por matéria):

| Matéria | Nota média | Nº de alunos |
|---|---|---|
| Matemática | **60,98** | 56 |
| Biologia | 60,67 | 38 |
| Redação | 59,31 | 56 |
| Filosofia | 59,08 | 42 |
| Inglês | 58,80 | 49 |
| Física | 58,64 | 45 |
| Português | 58,18 | 56 |
| Química | 58,18 | 36 |
| História | 57,08 | 40 |
| Geografia | 55,80 | 38 |
| Sociologia | **54,77** | 44 |

**Nota de simulados** (cobertura parcial — só Matemática e Física têm volume substancial):

| Matéria | Nota média | Nº de respostas válidas |
|---|---|---|
| Matemática | 60,73 | 362 |
| Física | 59,59 | 94 |

**Resposta/Leitura:** Matemática e Biologia lideram no diagnóstico de entrada com melhor desempenho; Sociologia e Geografia aparecem com as menores médias. Usamos o diagnóstico como indicador principal desta resposta, já que cobre todas as 11 matérias com volume razoável; a nota de simulados é citada como complementar.

---

## 4. Indicadores e inferências complementares

Produzi as seguintes análises adicionais:

- **Nota de diagnóstico prevê nota final do vestibular?** Correlação de 0,25 (fraca a moderada) entre a nota de diagnóstico e a nota final do vestibular. Essa leitura que foi feita precisa de uma ressalva importante sobre o volume: a tabela `Matriculas` fornecida nesta base tem apenas 41 alunos distintos no total (500 linhas da amostra são, majoritariamente, o mesmo aluno matriculado em matérias diferentes). O que eu quero dizer com isso, o diagnóstico de entrada só está disponível para esses 41 alunos, não para o universo completo da rede.

- **Bolsa x aprovação:** alunos sem bolsa aprovam a 50,0%; alunos com bolsa, a 41,4%. Resultado
  contraintuitivo à primeira vista — não deve ser lido como "a bolsa reduz a chance de aprovação"
  sem investigação mais profunda, já que provavelmente reflete fatores socioeconômicos
  correlacionados não capturados diretamente na base.
- **Escola de origem x aprovação:** privada 43,8%, federal 43,3%, pública 38,7% — diferença
  moderada, com escola pública levemente abaixo das demais.
- **Canal de captação x aprovação:** feira escolar (42,0%) e indicação (40,6%) têm as maiores
  taxas de aprovação entre canais identificados; Google tem a menor (33,3%).
- **Cancelamento por matéria:** maior taxa de cancelamento em Inglês (8,2%) e Química (8,3%);
  menor em Sociologia (4,5%) e Filosofia (4,8%).

- Outros indicadores como:
  **Aprovação por universidade**
  **Aprovação por Curso**
  **Distrribuição por modalidade de vaga**

---

## 5. Recomendações para a coordenação do cursinho

1. **Padronizar cadastro de matéria e categorias na origem** (dropdown fixo, não texto livre) — a
   base trouxe múltiplas grafias para a mesma categoria em praticamente toda coluna categórica.

2. **Unificar o formato de data no cadastro** (idealmente ISO `AAAA-MM-DD`). Tendo a data unificada, o cadastro é feito de maneira 'limpa' sem possíveis erros de código e demonstração na hora de pesquisar um aluno ou professor.

3. **Travar duplicidade de cadastro** — configurar o sistema pra não deixar a mesma pessoa ou o mesmo evento ser cadastrado duas vezes por engano.

4. **Sempre referenciar `professor_id`/`aluno_id`/`oferta_id` nas tabelas fato**, nunca nome
   "achatado" em texto livre. Evita confusões na demonstração e facilita na hora das relações para decisões estratégicas.

5. **Ampliar a captura de presença e de resultados de simulado** — o sistema do cursinho não está guardando esses dados de forma completa hoje — e isso limita o quanto é possível confiar nessas análises.

6. **Investigar Sociologia e Geografia** como candidatas a reforço pedagógico (menor nota de
   diagnóstico), e **Inglês/Química** quanto à causa do cancelamento mais alto.

7. **Revisitar a política de bolsas** com uma análise mais profunda antes de qualquer decisão — o
   achado de bolsistas aprovando menos, nesta amostra, provavelmente reflete fatores não
   capturados na base, e não deve ser interpretado como a bolsa "prejudicando" o resultado.

## 6. Análises adicionais (indicadores com base mais robusta)

![Distribuição da nota final do vestibular](fig_distribuicao_nota_final.png)

*Histograma com a nota final de todos os 339 aprovados. A distribuição segue um formato próximo
do normal, centrada em torno de 720-725 pontos, sem assimetria forte — não há um grupo separado de
notas muito baixas "escapando" pela borda da aprovação, o que sugere que os aprovados formam um
grupo relativamente homogêneo em desempenho.*

![Top 10 universidades por número de aprovações](fig_aprovacao_universidade.png)

*UECE (60 aprovações) e UFC (51) concentram a maior parte das aprovações, seguidas por UNILAB
(35), UERN (33) e UFRN (32) — as 5 primeiras já respondem por boa parte do total. Interessante
para a coordenação identificar se o preparo do cursinho está alinhado ao perfil de prova dessas
instituições específicas.*

![Top 10 cursos por número de aprovações](fig_aprovacao_curso.png)

*Enfermagem (28), Arquitetura, Engenharia de Software e Odontologia (27 cada) lideram os cursos
com mais aprovações — uma distribuição bem menos concentrada que a de universidades, sem um curso
dominante isolado.*

![Distribuição das aprovações por modalidade de vaga](fig_modalidade_vaga.png)

*Ampla concorrência responde por 32,7% das aprovações; as demais modalidades de cota (PCD 18,9%,
Cota escola pública 17,1%, PPI 14,7%) somadas já superam a ampla concorrência — um dado relevante
para a coordenação entender o peso real das políticas de cota no resultado final da rede.*

![Taxa de aprovação por faixa etária](fig_idade_aprovacao.png)

*Alunos de 18 a 21+ anos aprovam a taxas parecidas (37% a 41%), com leve tendência de alunos mais
velhos (21+) aprovarem um pouco mais (40,9%) que os de 18 anos (37,3%) — diferença pequena, não
suficiente para afirmar que idade seja um fator determinante. A faixa "17 ou menos" tem só 2
alunos na base, volume baixo demais para qualquer leitura.*

![Tempo de finalização do simulado x nota obtida](fig_tempo_x_nota.png)

*Correlação de apenas 0,08 entre tempo de finalização e nota — praticamente nula. Terminar mais
rápido ou mais devagar não parece, nesta base, estar associado a nota melhor ou pior; a velocidade
de resposta não é, isoladamente, um indicador de domínio do conteúdo.*

### O que é `preco_lista` e o que dá pra inferir dela

`preco_lista` (tabela `Ofertas_Curso`) é o valor de tabela de cada oferta de curso
(turma/matéria/turno/unidade/ano) — não é necessariamente o que cada aluno pagou de fato, já que
isso depende de bolsa/desconto (`Matriculas.bolsa_percentual`). Varia de R$ 850 a R$ 1.800 entre
as 220 ofertas da base.

![Preço de lista x carga horária da oferta](fig_preco_x_carga.png)

*Cada ponto é uma oferta de curso. Se o preço fosse definido principalmente pela quantidade de
horas de aula, os pontos formariam uma linha ascendente clara. Não é o caso — a correlação é de
apenas 0,08, praticamente nula. Ou seja, a carga horária não parece ser o principal fator de
precificação das ofertas nesta base.*

![Preço médio por hora de aula, por modalidade](fig_preco_por_hora_modalidade.png)

*Quando o preço é ajustado pela carga horária (R$ por hora de aula, não o preço total), a
modalidade Presencial é a que sai proporcionalmente mais cara (R$ 33,50/hora), seguida de Híbrido
(R$ 31,76/hora) e Online (R$ 28,94/hora) — uma diferença moderada, mas consistente com o custo
esperado de estrutura física.*

![Receita potencial por turma e por unidade](fig_receita_potencial.png)

*Soma do preço de lista de todas as matrículas registradas, agrupada por turma (esquerda) e por
unidade (direita). "Extensivo A" concentra a maior receita potencial entre as turmas, e a unidade
"Online" lidera entre as unidades — resultado que precisa ser lido com cautela, já que
`Matriculas` cobre só 41 alunos nesta base, então isso é mais uma ordem de grandeza indicativa do
que a receita real da rede.*

![Preço médio das ofertas cursadas, por status de aprovação](fig_preco_x_aprovacao.png)

*Compara o preço médio das ofertas cursadas por quem foi aprovado (R$ 1.236, em média) e por quem
não foi (R$ 1.243) — a diferença é pequena e não sustenta a ideia de que "pagar mais caro" esteja
associado a melhor resultado no vestibular. Também limitado pela cobertura de `Matriculas` (23 não
aprovados e 18 aprovados na comparação).*
---
