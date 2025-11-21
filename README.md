# Solução de Otimização de Projetos de Impacto Social

## 📋 Sobre o Projeto

Este projeto implementa uma solução de **Programação Dinâmica** para otimização de alocação de recursos em projetos de impacto social, utilizando o algoritmo clássico do **Problema da Mochila (Knapsack Problem)**.

A solução foi desenvolvida para a disciplina **Dynamic Programming** da FIAP, alinhada com os temas da **Global Solution**, focando em problemas sociais e de sustentabilidade.

## 🎯 Objetivo

Maximizar o impacto social total dentro de um orçamento limitado, selecionando a combinação ótima de projetos sociais que oferece o maior retorno em termos de impacto para a sociedade.

## 🔧 Tecnologias Utilizadas

- **Python 3.8+** (apenas bibliotecas padrão)
- **functools** - Decorador `@lru_cache` para memoização
- **json** - Exportação de resultados
- **datetime** - Timestamps nos relatórios
- **typing** - Type hints para melhor documentação do código

## 📦 Estrutura do Projeto

```
Dinamic/
│
├── projeto_otimizacao.py    # Código principal da solução
├── README.md                # Este arquivo
├── relatorio_otimizacao.txt # Relatório gerado (após execução)
└── resultados_otimizacao.json # Resultados em JSON (após execução)
```

## 🚀 Como Executar

### Pré-requisitos

Nenhuma dependência externa necessária! O código usa apenas bibliotecas padrão do Python 3.8+.

### Execução

```bash
python projeto_otimizacao.py
```

## 📊 Funcionalidades Implementadas

### 1. Formulação do Problema
- **Entrada**: Lista de projetos sociais com custo, impacto, categoria, prazo e região
- **Saída**: Conjunto ótimo de projetos selecionados com relatórios detalhados
- **Objetivo**: Maximizar impacto social dentro do orçamento disponível

### 2. Ordenação com Merge Sort Recursivo
- Implementação recursiva do algoritmo Merge Sort
- Ordenação de estruturas de dados (lista de dicionários, similar a DataFrame) por diferentes critérios:
  - Impacto social
  - Custo
  - Razão impacto/custo
- Complexidade: O(n log n)

### 3. Problema da Mochila com Recursão e Memoização
- Solução do problema da mochila 0/1 usando programação dinâmica
- **Recursão**: Explora todas as combinações possíveis
- **Memoização**: 
  - Decorador `@lru_cache` do Python
  - Dicionário manual `self.memo`
- Reduz complexidade de O(2^n) para O(n × capacidade)

### 4. Estrutura de Saída
- **Relatório Textual**: Análise completa formatada
- **JSON**: Resultados estruturados para integração
- **Estatísticas**: Agregações por categoria, região, etc.

## 📈 Dados de Entrada

O projeto inclui **25 projetos sociais diversos** cobrindo:
- **Categorias**: Educação, Saúde, Meio Ambiente, Infraestrutura, Tecnologia, Social, Energia, Cultura, Esporte, Economia
- **Regiões**: Norte, Nordeste, Sudeste, Sul
- **Custos**: R$ 60.000 a R$ 300.000
- **Impactos**: 65 a 95 pontos (escala 1-100)
- **Prazos**: 6 a 24 meses

## 📝 Exemplo de Projetos

1. Educação Digital em Comunidades Rurais
2. Hortas Comunitárias Sustentáveis
3. Programa de Capacitação Profissional
4. Sistema de Água Potável
5. Centro de Apoio à Mulher
6. Energia Solar para Escolas
... e mais 19 projetos

## 🔍 Explicação das Funções Principais

### `merge_sort_recursivo()`
Ordena projetos usando o algoritmo Merge Sort de forma recursiva. Divide a lista ao meio, ordena cada metade recursivamente e combina os resultados.

### `mochila_recursiva_memoizada()`
Função central que resolve o problema da mochila. Para cada projeto, decide se deve incluí-lo ou não, maximizando o impacto total. Usa memoização para evitar recálculos.

### `resolver_otimizacao()`
Orquestra a resolução completa, chamando a função recursiva e organizando os resultados finais.

### `gerar_relatorio()`
Gera relatório textual completo com todos os resultados, estatísticas e análises.

## 📊 Resultados Esperados

Ao executar o programa, você obterá:

1. **Lista ordenada** dos projetos por diferentes critérios
2. **Conjunto ótimo** de projetos selecionados
3. **Impacto total maximizado**
4. **Custo total** e percentual de utilização do orçamento
5. **Relatório detalhado** em arquivo texto
6. **Resultados estruturados** em JSON

## 🎓 Conceitos de Programação Dinâmica Aplicados

1. **Subestrutura Ótima**: A solução ótima contém soluções ótimas para subproblemas
2. **Sobreposição de Subproblemas**: Muitos subproblemas são recalculados (resolvido com memoização)
3. **Memoização Top-Down**: Cache de resultados para evitar recálculos
4. **Recursão**: Explora todas as possibilidades de forma sistemática

## 📚 Documentação

Toda a documentação está incluída neste README e nos comentários detalhados no código.

## 🔬 Complexidade

- **Merge Sort**: O(n log n) tempo, O(n) espaço
- **Problema da Mochila**: O(n × capacidade) tempo e espaço com memoização
- **Sem memoização**: O(2^n) - exponencial (inviável para n > 20)

## 💡 Aplicações Práticas

Esta solução pode ser aplicada em:
- Organizações não-governamentais (ONGs)
- Fundações e institutos sociais
- Governos para alocação de recursos públicos
- Empresas com programas de responsabilidade social
- Agências de desenvolvimento internacional

## 🎯 Alinhamento com Global Solution

A solução aborda temas centrais da Global Solution da FIAP:
- **Sustentabilidade**: Projetos ambientais e de energia renovável
- **Inclusão Social**: Projetos de educação, saúde e apoio social
- **Tecnologia para o Bem**: Inclusão digital e inovação social
- **Desenvolvimento Sustentável**: Projetos que geram impacto positivo

## 📄 Licença

Este projeto foi desenvolvido para fins acadêmicos na disciplina Dynamic Programming da FIAP.

## 👨‍💻 Autor

Desenvolvido como solução para a disciplina Dynamic Programming - FIAP

## 📞 Contato

Para dúvidas ou sugestões sobre a implementação, consulte os comentários no código e esta documentação.

---

**Nota**: Esta solução foi desenvolvida com foco educacional, demonstrando conceitos avançados de programação dinâmica, recursão e memoização aplicados a um problema real de otimização de recursos sociais.

