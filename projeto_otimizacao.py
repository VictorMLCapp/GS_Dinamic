"""
Solução de Otimização de Projetos de Impacto Social
Usando Programação Dinâmica e Problema da Mochila

Disciplina: Dynamic Programming
Global Solution - FIAP

Autores:
Victor Mattenhauer Lopes Capp - RM 555753
Igor Brunelli Ralo - RM 555035
Artur Alves Tenca - RM 555171


Problema: Otimização de Alocação de Recursos para Projetos Sociais
Objetivo: Maximizar o impacto social dentro de um orçamento limitado
"""
from functools import lru_cache
from typing import List, Tuple, Dict
import json
from datetime import datetime


class ProjetoSocial:
    """
    Classe que representa um projeto social com suas características.
    """
    def __init__(self, id_projeto: int, nome: str, custo: float, 
                 impacto: int, categoria: str, prazo: int, regiao: str):
        self.id = id_projeto
        self.nome = nome
        self.custo = custo
        self.impacto = impacto  # Pontuação de impacto social (1-100)
        self.categoria = categoria
        self.prazo = prazo  # Prazo em meses
        self.regiao = regiao
    
    def __repr__(self):
        return f"Projeto({self.id}: {self.nome}, Custo: R${self.custo:.2f}, Impacto: {self.impacto})"


class OtimizadorProjetos:
    """
    Classe principal para otimização de projetos usando Programação Dinâmica.
    """
    
    def __init__(self, projetos: List[ProjetoSocial], orcamento_maximo: float):
        self.projetos = projetos
        self.orcamento_maximo = orcamento_maximo
        self.n = len(projetos)
        self.memo = {}  # Memoização manual para o problema da mochila
        
    def merge_sort_recursivo(self, arr: List[ProjetoSocial], 
                            criterio: str = 'impacto') -> List[ProjetoSocial]:
        """
        Implementa Merge Sort recursivo para ordenar projetos.
        
        Args:
            arr: Lista de projetos a serem ordenados
            criterio: Critério de ordenação ('impacto', 'custo', 'razao_impacto_custo')
        
        Returns:
            Lista ordenada de projetos
        """
        # Caso base: lista com 0 ou 1 elemento já está ordenada
        if len(arr) <= 1:
            return arr
        
        # Divide a lista ao meio
        meio = len(arr) // 2
        esquerda = arr[:meio]
        direita = arr[meio:]
        
        # Recursão: ordena as duas metades
        esquerda_ordenada = self.merge_sort_recursivo(esquerda, criterio)
        direita_ordenada = self.merge_sort_recursivo(direita, criterio)
        
        # Combina as duas metades ordenadas
        return self._merge(esquerda_ordenada, direita_ordenada, criterio)
    
    def _merge(self, esquerda: List[ProjetoSocial], 
              direita: List[ProjetoSocial], 
              criterio: str) -> List[ProjetoSocial]:
        """
        Função auxiliar para combinar duas listas ordenadas.
        
        Args:
            esquerda: Lista ordenada da esquerda
            direita: Lista ordenada da direita
            criterio: Critério de comparação
        
        Returns:
            Lista combinada e ordenada
        """
        resultado = []
        i = j = 0
        
        # Função para obter valor de comparação
        def get_valor(projeto, crit):
            if crit == 'impacto':
                return projeto.impacto
            elif crit == 'custo':
                return projeto.custo
            elif crit == 'razao_impacto_custo':
                return projeto.impacto / projeto.custo if projeto.custo > 0 else 0
            return 0
        
        # Combina elementos em ordem decrescente (maior impacto primeiro)
        while i < len(esquerda) and j < len(direita):
            if get_valor(esquerda[i], criterio) >= get_valor(direita[j], criterio):
                resultado.append(esquerda[i])
                i += 1
            else:
                resultado.append(direita[j])
                j += 1
        
        # Adiciona elementos restantes
        resultado.extend(esquerda[i:])
        resultado.extend(direita[j:])
        
        return resultado
    
    def ordenar_dataframe(self, dados: List[Dict], 
                         criterio: str = 'impacto') -> List[Dict]:
        """
        Ordena uma lista de dicionários (estrutura similar a DataFrame) usando Merge Sort recursivo.
        
        Args:
            dados: Lista de dicionários com projetos (estrutura tipo DataFrame)
            criterio: Critério de ordenação ('impacto', 'custo', 'razao_impacto_custo')
        
        Returns:
            Lista de dicionários ordenada
        """
        # Converte lista de dicionários para lista de objetos ProjetoSocial
        projetos_lista = []
        for row in dados:
            projeto = ProjetoSocial(
                row['id'],
                row['nome'],
                row['custo'],
                row['impacto'],
                row['categoria'],
                row['prazo'],
                row['regiao']
            )
            projetos_lista.append(projeto)
        
        # Ordena usando merge sort recursivo
        projetos_ordenados = self.merge_sort_recursivo(projetos_lista, criterio)
        
        # Converte de volta para lista de dicionários (estrutura tipo DataFrame)
        dados_ordenados = [
            {
                'id': p.id,
                'nome': p.nome,
                'custo': p.custo,
                'impacto': p.impacto,
                'categoria': p.categoria,
                'prazo': p.prazo,
                'regiao': p.regiao
            }
            for p in projetos_ordenados
        ]
        
        return dados_ordenados
    
    @lru_cache(maxsize=None)
    def mochila_recursiva_memoizada(self, i: int, capacidade: float) -> Tuple[int, List[int]]:
        """
        Resolve o problema da mochila usando recursão com memoização.
        
        Esta função implementa o algoritmo clássico do problema da mochila 0/1,
        onde cada projeto pode ser escolhido ou não, maximizando o impacto total
        dentro do orçamento disponível.
        
        Args:
            i: Índice do projeto atual (começa em n-1)
            capacidade: Capacidade restante (orçamento disponível)
        
        Returns:
            Tupla (impacto_maximo, lista_de_ids_selecionados)
        """
        # Caso base: sem projetos ou sem capacidade
        if i < 0 or capacidade <= 0:
            return (0, [])
        
        # Verifica memoização
        chave = (i, capacidade)
        if chave in self.memo:
            return self.memo[chave]
        
        projeto_atual = self.projetos[i]
        
        # Caso 1: Não incluir o projeto atual
        impacto_sem, ids_sem = self.mochila_recursiva_memoizada(i - 1, capacidade)
        
        # Caso 2: Incluir o projeto atual (se couber no orçamento)
        if projeto_atual.custo <= capacidade:
            impacto_com, ids_com = self.mochila_recursiva_memoizada(
                i - 1, capacidade - projeto_atual.custo
            )
            impacto_com += projeto_atual.impacto
            ids_com = ids_com + [projeto_atual.id]
        else:
            impacto_com = -1
            ids_com = []
        
        # Escolhe a melhor opção
        if impacto_com > impacto_sem:
            resultado = (impacto_com, ids_com)
        else:
            resultado = (impacto_sem, ids_sem)
        
        # Armazena na memoização
        self.memo[chave] = resultado
        return resultado
    
    def resolver_otimizacao(self) -> Dict:
        """
        Resolve o problema de otimização e retorna os resultados.
        
        Returns:
            Dicionário com resultados da otimização
        """
        # Limpa memoização anterior
        self.memo.clear()
        self.mochila_recursiva_memoizada.cache_clear()
        
        # Resolve o problema da mochila
        impacto_maximo, ids_selecionados = self.mochila_recursiva_memoizada(
            self.n - 1, self.orcamento_maximo
        )
        
        # Obtém detalhes dos projetos selecionados
        projetos_selecionados = [
            p for p in self.projetos if p.id in ids_selecionados
        ]
        
        custo_total = sum(p.custo for p in projetos_selecionados)
        impacto_total = sum(p.impacto for p in projetos_selecionados)
        
        return {
            'projetos_selecionados': projetos_selecionados,
            'impacto_total': impacto_total,
            'custo_total': custo_total,
            'orcamento_utilizado': (custo_total / self.orcamento_maximo) * 100,
            'numero_projetos': len(projetos_selecionados),
            'ids_selecionados': ids_selecionados
        }
    
    def gerar_relatorio(self, resultados: Dict) -> str:
        """
        Gera um relatório detalhado dos resultados.
        
        Args:
            resultados: Dicionário com resultados da otimização
        
        Returns:
            String com relatório formatado
        """
        relatorio = "\n" + "="*80 + "\n"
        relatorio += "RELATÓRIO DE OTIMIZAÇÃO DE PROJETOS SOCIAIS\n"
        relatorio += "="*80 + "\n\n"
        
        relatorio += f"Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n"
        relatorio += f"Orçamento Máximo: R$ {self.orcamento_maximo:,.2f}\n"
        relatorio += f"Total de Projetos Disponíveis: {self.n}\n\n"
        
        relatorio += "-"*80 + "\n"
        relatorio += "RESULTADOS DA OTIMIZAÇÃO\n"
        relatorio += "-"*80 + "\n"
        relatorio += f"Impacto Total Maximizado: {resultados['impacto_total']} pontos\n"
        relatorio += f"Custo Total: R$ {resultados['custo_total']:,.2f}\n"
        relatorio += f"Orçamento Utilizado: {resultados['orcamento_utilizado']:.2f}%\n"
        relatorio += f"Número de Projetos Selecionados: {resultados['numero_projetos']}\n\n"
        
        relatorio += "-"*80 + "\n"
        relatorio += "PROJETOS SELECIONADOS\n"
        relatorio += "-"*80 + "\n\n"
        
        for i, projeto in enumerate(resultados['projetos_selecionados'], 1):
            relatorio += f"{i}. {projeto.nome}\n"
            relatorio += f"   ID: {projeto.id}\n"
            relatorio += f"   Categoria: {projeto.categoria}\n"
            relatorio += f"   Região: {projeto.regiao}\n"
            relatorio += f"   Custo: R$ {projeto.custo:,.2f}\n"
            relatorio += f"   Impacto: {projeto.impacto} pontos\n"
            relatorio += f"   Prazo: {projeto.prazo} meses\n"
            relatorio += f"   Razão Impacto/Custo: {projeto.impacto/projeto.custo:.4f}\n\n"
        
        # Estatísticas por categoria
        relatorio += "-"*80 + "\n"
        relatorio += "ESTATÍSTICAS POR CATEGORIA\n"
        relatorio += "-"*80 + "\n\n"
        
        categorias = {}
        for projeto in resultados['projetos_selecionados']:
            if projeto.categoria not in categorias:
                categorias[projeto.categoria] = {'count': 0, 'custo': 0, 'impacto': 0}
            categorias[projeto.categoria]['count'] += 1
            categorias[projeto.categoria]['custo'] += projeto.custo
            categorias[projeto.categoria]['impacto'] += projeto.impacto
        
        for categoria, stats in categorias.items():
            relatorio += f"{categoria}:\n"
            relatorio += f"  Projetos: {stats['count']}\n"
            relatorio += f"  Custo Total: R$ {stats['custo']:,.2f}\n"
            relatorio += f"  Impacto Total: {stats['impacto']} pontos\n\n"
        
        relatorio += "="*80 + "\n"
        
        return relatorio


def criar_projetos_exemplo() -> List[ProjetoSocial]:
    """
    Cria uma lista de pelo menos 20 projetos sociais diversos.
    
    Returns:
        Lista de objetos ProjetoSocial
    """
    projetos = [
        ProjetoSocial(1, "Educação Digital em Comunidades Rurais", 150000, 85, "Educação", 12, "Norte"),
        ProjetoSocial(2, "Hortas Comunitárias Sustentáveis", 80000, 70, "Meio Ambiente", 6, "Sudeste"),
        ProjetoSocial(3, "Programa de Capacitação Profissional", 200000, 90, "Educação", 18, "Nordeste"),
        ProjetoSocial(4, "Sistema de Água Potável", 300000, 95, "Infraestrutura", 24, "Norte"),
        ProjetoSocial(5, "Centro de Apoio à Mulher", 120000, 80, "Social", 12, "Sudeste"),
        ProjetoSocial(6, "Energia Solar para Escolas", 250000, 88, "Energia", 18, "Nordeste"),
        ProjetoSocial(7, "Programa de Alimentação Escolar", 180000, 75, "Saúde", 12, "Norte"),
        ProjetoSocial(8, "Oficinas de Artesanato Sustentável", 60000, 65, "Cultura", 6, "Nordeste"),
        ProjetoSocial(9, "Telemedicina em Áreas Remotas", 220000, 92, "Saúde", 12, "Norte"),
        ProjetoSocial(10, "Biblioteca Comunitária Digital", 95000, 72, "Educação", 9, "Sudeste"),
        ProjetoSocial(11, "Reciclagem e Geração de Renda", 110000, 78, "Meio Ambiente", 12, "Sudeste"),
        ProjetoSocial(12, "Programa de Inclusão Digital para Idosos", 75000, 68, "Tecnologia", 9, "Sul"),
        ProjetoSocial(13, "Apoio a Pequenos Empreendedores", 140000, 82, "Economia", 12, "Nordeste"),
        ProjetoSocial(14, "Saneamento Básico em Favelas", 280000, 93, "Infraestrutura", 24, "Sudeste"),
        ProjetoSocial(15, "Programa de Combate à Fome", 160000, 88, "Social", 12, "Norte"),
        ProjetoSocial(16, "Centro de Esportes e Lazer", 130000, 74, "Esporte", 12, "Sul"),
        ProjetoSocial(17, "Capacitação em Energias Renováveis", 170000, 85, "Energia", 15, "Nordeste"),
        ProjetoSocial(18, "Programa de Alfabetização de Adultos", 90000, 76, "Educação", 12, "Norte"),
        ProjetoSocial(19, "Apoio Psicossocial a Vítimas de Violência", 105000, 79, "Saúde", 12, "Sudeste"),
        ProjetoSocial(20, "Sistema de Coleta Seletiva Inteligente", 195000, 87, "Meio Ambiente", 18, "Sudeste"),
        ProjetoSocial(21, "Programa de Apoio a Refugiados", 210000, 89, "Social", 18, "Sudeste"),
        ProjetoSocial(22, "Inclusão de Pessoas com Deficiência no Mercado", 125000, 81, "Social", 12, "Sul"),
        ProjetoSocial(23, "Agricultura Familiar Sustentável", 145000, 83, "Meio Ambiente", 15, "Nordeste"),
        ProjetoSocial(24, "Programa de Prevenção de Doenças", 100000, 77, "Saúde", 12, "Norte"),
        ProjetoSocial(25, "Centro de Inovação Tecnológica", 240000, 91, "Tecnologia", 18, "Sudeste")
    ]
    
    return projetos


def main():
    """
    Função principal que executa a solução completa.
    """
    print("="*80)
    print("SISTEMA DE OTIMIZAÇÃO DE PROJETOS DE IMPACTO SOCIAL")
    print("Usando Programação Dinâmica e Problema da Mochila")
    print("="*80)
    
    # Cria projetos
    projetos = criar_projetos_exemplo()
    print(f"\n✓ {len(projetos)} projetos criados com sucesso!")
    
    # Define orçamento
    orcamento = 1500000.0  # R$ 1.5 milhão
    print(f"✓ Orçamento disponível: R$ {orcamento:,.2f}")
    
    # Cria otimizador
    otimizador = OtimizadorProjetos(projetos, orcamento)
    
    # Cria estrutura de dados (similar a DataFrame)
    dados = [
        {
            'id': p.id,
            'nome': p.nome,
            'custo': p.custo,
            'impacto': p.impacto,
            'categoria': p.categoria,
            'prazo': p.prazo,
            'regiao': p.regiao
        }
        for p in projetos
    ]
    
    print("\n" + "-"*80)
    print("ORDENAÇÃO DOS DADOS (Merge Sort Recursivo)")
    print("-"*80)
    
    # Ordena por impacto
    dados_ordenados_impacto = otimizador.ordenar_dataframe(dados, 'impacto')
    print("\nTop 5 projetos por impacto:")
    print(f"{'Nome':<50} {'Impacto':<10} {'Custo (R$)':<15}")
    print("-" * 75)
    for item in dados_ordenados_impacto[:5]:
        print(f"{item['nome']:<50} {item['impacto']:<10} {item['custo']:>15,.2f}")
    
    # Ordena por razão impacto/custo
    dados_ordenados_razao = otimizador.ordenar_dataframe(dados, 'razao_impacto_custo')
    print("\nTop 5 projetos por razão impacto/custo:")
    print(f"{'Nome':<50} {'Razão':<10} {'Impacto':<10} {'Custo (R$)':<15}")
    print("-" * 85)
    for item in dados_ordenados_razao[:5]:
        razao = item['impacto'] / item['custo'] if item['custo'] > 0 else 0
        print(f"{item['nome']:<50} {razao:<10.4f} {item['impacto']:<10} {item['custo']:>15,.2f}")
    
    print("\n" + "-"*80)
    print("RESOLVENDO PROBLEMA DA MOCHILA (Recursão + Memoização)")
    print("-"*80)
    
    # Resolve otimização
    resultados = otimizador.resolver_otimizacao()
    
    # Gera relatório
    relatorio = otimizador.gerar_relatorio(resultados)
    print(relatorio)
    
    # Salva relatório em arquivo
    with open('relatorio_otimizacao.txt', 'w', encoding='utf-8') as f:
        f.write(relatorio)
    
    print("✓ Relatório salvo em 'relatorio_otimizacao.txt'")
    
    # Salva resultados em JSON
    resultados_json = {
        'orcamento_maximo': orcamento,
        'impacto_total': resultados['impacto_total'],
        'custo_total': resultados['custo_total'],
        'orcamento_utilizado_percent': resultados['orcamento_utilizado'],
        'numero_projetos': resultados['numero_projetos'],
        'projetos': [
            {
                'id': p.id,
                'nome': p.nome,
                'custo': p.custo,
                'impacto': p.impacto,
                'categoria': p.categoria,
                'prazo': p.prazo,
                'regiao': p.regiao
            }
            for p in resultados['projetos_selecionados']
        ]
    }
    
    with open('resultados_otimizacao.json', 'w', encoding='utf-8') as f:
        json.dump(resultados_json, f, indent=2, ensure_ascii=False)
    
    print("✓ Resultados salvos em 'resultados_otimizacao.json'")
    
    return resultados


if __name__ == "__main__":
    main()

