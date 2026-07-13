# AprovaEdu Analytics — Desafio Técnico de Analista de Dados

Solução para o desafio técnico da Logap I.T. Solutions: leitura, tratamento e modelagem de uma
base fictícia de cursinho pré-vestibular (alunos, professores, matérias, cursos, simulados,
presença e aprovações), com indicadores, inferências e recomendações práticas para a coordenação
pedagógica.

## Estrutura do projeto

```
aprovaedu-analytics/
├── data/
│   ├── raw/            # base original fornecida (.xlsx) interessante sempre fazer copia
│   └── processed/      # saída do notebook: base tratada em Star Schema, CSV
├── notebooks/
│   └── 01_analise_pre_vestibular.ipynb   # processo completo, tratado do início ao fim
├── reports/
│   ├── relatorio_final.md               # respostas às 4 perguntas + indicadores + recomendações
│   └── fig_*.png                        # gráficos gerados pelo notebook
└── README.md
```

## Ferramentas utilizadas

- **Python 3** (`pandas`, `numpy`, `matplotlib`, `unicodedata`, `Claude Code`)
- **Jupyter Notebook**, via VS Code
- Todo o tratamento (leitura, limpeza, modelagem, análise) acontece dentro do notebook — não há
  dependência de banco de dados ou de tratamento externo em outra ferramenta nesta entrega.

## Como rodar o projeto

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install pandas numpy matplotlib jupyter openpyxl
```

Abra `notebooks/01_analise_pre_vestibular.ipynb` no VS Code, selecione o kernel do `venv`
(**Select Kernel** no canto superior direito) e rode todas as células em ordem (`Run All`). O
notebook lê `data/raw/base_pre_vestibular_dicionario_amostras.xlsx`, faz todo o tratamento,
exporta a base tratada para `data/processed/` e gera os gráficos em `reports/`.

## Decisões técnicas e analíticas relevantes

- **Volume de dados**: o arquivo fornecido rotula as abas como `Amostra_*` e menciona, numa aba
  `Resumo`, um volume "completo" maior em algumas tabelas. Como este `.xlsx` foi toda a base
  recebida para o desafio, foi tratado o volume disponível como o universo analítico válido desta
  entrega, sinalizando pontualmente onde isso afeta a robustez de um indicador.

- **Normalização de categorias**: implementada ignorando acentuação e caixa (via `unicodedata`),
  mapeando cada variante para uma forma canônica única — corrige o problema de, por exemplo,
  `"Online"` e `"online"` persistirem como categorias diferentes.

- **Normalização de matéria**: dicionário de mapeamento explícito; valor fora do mapa vira visível
  para auditoria, em vez de ser silenciosamente mal classificado.

- **Datas em formatos mistos**: parser em cascata testando os 4 formatos observados, aplicado em
  todas as colunas de data da base (incluindo `data_nascimento`/`data_cadastro` de `Estudantes`,
  que exigiu uma segunda passada de revisão).

- **Duplicidade de professor**: removido o registro sinalizado como duplicata de cadastro.

- **Duplicidade de aprovação**: identificamos 15 linhas em `Aprovacoes` marcadas com o valor
  `"Cadastro duplicado?"` na coluna `chamada`; confirmamos rigorosamente (comparando aluno,
  universidade, curso, nota e data) que todas as 15 são duplicatas exatas de um registro já
  existente, e removemos essas linhas.

- **`justificativa` nula**: preenchida como `"Sem justificativa"`.

- **`tentativas` nula**: preenchida como `0` (ausência de tentativa registrada).

- **`bolsa_percentual` nula**: mantida como valor ausente (não convertida para texto), preservando
  a possibilidade de calcular médias corretamente; criada uma coluna auxiliar booleana
  (`bolsa_informada`) para quem precisar reportar a cobertura desse dado.

- **`inicio_simulado`**: separado em data e hora, com uma coluna adicional (`tem_horario`)
  sinalizando as linhas sem horário registrado, sem comprometer o tipo de dado da coluna de hora.

- **Outlier de nota > 100**: mantido na base (não removido silenciosamente), mas sinalizado numa
  coluna booleana (`nota_valida`) para que qualquer indicador possa excluí-lo de forma explícita.

- **Modelagem dimensional**: dimensões (`Dim_Professor`, `Dim_Estudante`, `Dim_Oferta`,
  `Dim_Simulado`) e fatos (`Fato_Matricula`, `Fato_Aprovacao`, `Fato_Aula`, `Fato_Presenca`,
  `Fato_Simulado_Resultado`) — `Presencas_Aulas` é um caso clássico de *factless fact table*




  (Kimball): a métrica de negócio é a própria ocorrência do evento, não um valor numérico.

## Resultado

As respostas completas às 4 perguntas obrigatórias, os indicadores complementares e as
recomendações estão em [`reports/relatorio_final.md`](reports/relatorio_final.md).
