"""
Atividade Final - AED II - Rede Social
Ponto de partida em Python. Leia o README.md na raiz do repositório.

Este arquivo apenas carrega os dados. Todo o resto é com você:
crie suas próprias estruturas (hash, AVL, heap, grafo, ordenação)
em quantos arquivos quiser dentro desta pasta.
"""
import aedlib  # biblioteca base do projeto (obrigatória - não remova)
from tabela_hash import TabelaHash 
from grafo import Grafo
from arvore_avl import ArvoreAVL
from ranking import top_seguidos, top_curtidos, gerar_ranking
from util import validar_argumentos_extras

import sys
from datetime import datetime
import json



def main():

    if len(sys.argv) < 2:
        print("Uso: python main.py <comando> - Digite 'ajuda' para consultar os comandos.")
        return 1
    if sys.argv[1] == "ajuda":
        print("""
        *************************REDE SOCIAL - AED II*************************
        COMANDOS DISPONÍVEIS:
        
        BUSCAR @usuario
        SUGERIR @usuario K
        COMUNIDADES
        POSTS_ENTRE data1 data2
        TOP_SEGUIDOS k
        TOP_CURTIDOS k
        RANKING [--limite quantidade] [--json]

        Exemplos de uso:
        python main.py buscar "@Joao_silva" [--json]
        python main.py sugerir "@Joao_silva" 5 [--json]
        python main.py comunidades [--json]
        python main.py posts-entre 2023-01-01 2023-12-31 [--json]
        python main.py top-seguidos 10 [--json]
        python main.py top-curtidos 10 [--json]
        python main.py ranking [--limite 20] [--json]

        --limite  e --json são opcionais. O limite padrão é 20 e o formato padrão é texto.
        """)
        return

    comandos_validos = ["buscar", "sugerir", "comunidades", "posts-entre", "top-seguidos", "top-curtidos", "ranking"]
    
    if sys.argv[1].lower() not in comandos_validos:
        print(f"Comando inválido: {sys.argv[1]}. Digite 'ajuda' para consultar os comandos.")
        return 1

    usuarios, seguidores, posts = aedlib.social_carregar_dados()

    # COMANDO DE BUSCA DE USUARIO

    if sys.argv[1].lower() == "buscar":
        if len(sys.argv) < 3:
            print("Uso: python main.py buscar @usuario")
            return 1
        usuario = sys.argv[2]

        formato_json = validar_argumentos_extras(sys.argv[3:])

        if formato_json is None:
            return 1

        tamanho_tabela = int(len(usuarios) / 0.7) + 1  # Ajuste do tamanho da tabela hash para evitar colisões

        tabela_hash = TabelaHash(tamanho_tabela)

        for registro in usuarios:
            tabela_hash.inserir(registro)

        resultado = tabela_hash.buscar(usuario)

        if resultado is not None:
        
            contagem_seguindo = 0

            for relacao in seguidores:
                if relacao[0] == resultado[0]:
                    contagem_seguindo += 1

            contagem_seguidores = 0

            for relacao in seguidores:
                if relacao[1] == resultado[0]:
                    contagem_seguidores += 1

            contagem_posts = 0

            for post in posts:
                if post[1] == resultado[0]:
                    contagem_posts += 1

            if formato_json:
                print(json.dumps({
                    "ID": resultado[0],
                    "Usuário": resultado[1],
                    "Nome": resultado[2],
                    "Data de Cadastro": resultado[3],
                    "Seguindo": contagem_seguindo,
                    "Seguidores": contagem_seguidores,
                    "Posts": contagem_posts
                }, ensure_ascii=False, indent=4))
            else:
                print(f"Usuário encontrado:")
                print(f"ID: {resultado[0]}")
                print(f"Usuário: {resultado[1]}")
                print(f"Nome: {resultado[2]}")
                print(f"Data de Cadastro: {resultado[3]}")
                print(f"Seguindo: {contagem_seguindo}")
                print(f"Seguidores: {contagem_seguidores}")
                print(f"Quantidade de Posts: {contagem_posts}")

        else:
            print(f"Usuário {usuario} não encontrado.")
            return 1
        return 

    # COMANDO DE SUGESTÃO DE AMIGOS

    if sys.argv[1].lower() == "sugerir":
        if len(sys.argv) < 4:
            print("Uso: python main.py sugerir @usuario K")
            return 1

        usuario = sys.argv[2]

        if not sys.argv[3].isdigit():
            print("Erro: Informe um valor inteiro para K.")
            return 1
        quantidade = int(sys.argv[3])

        formato_json = validar_argumentos_extras(sys.argv[4:])
        if formato_json is None:
            return 1

        tamanho_tabela = int(len(usuarios) / 0.7) + 1

        tabela_hash = TabelaHash(tamanho_tabela) # Cria a tabela hash com o tamanho ajustado

        for registro in usuarios:
            tabela_hash.inserir(registro)

        resultado = tabela_hash.buscar(usuario)

        if resultado is None:
            print(f"Usuário {usuario} não encontrado.")
            return 1

        id_usuario = int(resultado[0])

        grafo = Grafo(len(usuarios))
        grafo.carregar_relacionamentos(seguidores) # Carrega os relacionamentos de seguidores no grafo

        sugestoes = grafo.sugerir(id_usuario, quantidade)

        if formato_json:
            resultados_json = []

            for sugestao in sugestoes:
                id_candidato = sugestao[0]
                conexoes_comuns = sugestao[1]

                for usuario_encontrado in usuarios:
                    if int(usuario_encontrado[0]) == id_candidato:
                        resultados_json.append({
                            "usuario": usuario_encontrado[1],
                            "nome": usuario_encontrado[2],
                            "conexoes_em_comum": conexoes_comuns
                        })
                        break

            print(json.dumps(resultados_json, ensure_ascii=False, indent=4))

        else:
            print(f"Sugestões de amigos para {usuario}:")

            for posicao, sugestao in enumerate(sugestoes, start=1):
                id_candidato = sugestao[0]
                conexoes_comuns = sugestao[1]

                for usuario_encontrado in usuarios:
                    if int(usuario_encontrado[0]) == id_candidato:
                        print(f"{posicao}. {usuario_encontrado[1]} ({usuario_encontrado[2]}) - Conexões em comum: {conexoes_comuns}")
                        break


    # COMANDO DE COMUNIDADES

    if sys.argv[1].lower() == "comunidades":
        
        
        formato_json = validar_argumentos_extras(sys.argv[2:])
        if formato_json is None:
            return 1
        
        
        grafo = Grafo(len(usuarios))
        grafo.carregar_relacionamentos(seguidores)

        comunidades = grafo.comunidades()
        isolados = grafo.contar_isolados()

        if formato_json:
            resultado_json = {
                "total_comunidades": len(comunidades),
                "tamanhos_comunidades": [
                    len(comunidade) for comunidade in comunidades
                ],
                "usuarios_isolados": isolados
            }

            print(json.dumps(resultado_json, ensure_ascii=False, indent=4))
            return

        print("RESULTADO DAS COMUNIDADES:")
        print(f"Total de comunidades encontradas: {len(comunidades)}")

        for posicao, comunidade in enumerate(comunidades, start=1):
            print(f"Comunidade {posicao}: {len(comunidade)} usuário(s)")


        print(f"\nUsuários isolados (sem conexões): {isolados}")
                      
    # COMANDO DE POSTS ENTRE DATAS

    if sys.argv[1].lower() == "posts-entre":
        if len(sys.argv) < 4:
            print("Uso: python main.py posts-entre data1 data2")
            return 1
        data_inicio = sys.argv[2]
        data_fim = sys.argv[3]

        if data_inicio > data_fim:
            print("Erro: data1 deve ser menor ou igual a data2.")
            return 1

        try:
            datetime.strptime(data_inicio, "%Y-%m-%d")
            datetime.strptime(data_fim, "%Y-%m-%d")
        except ValueError:
            print("Erro: As datas devem estar no formato YYYY-MM-DD.")
            return 1

        arvore = ArvoreAVL()

        for post in posts:
            arvore.inserir(post)


        resultados = arvore.buscar_intervalo(data_inicio, data_fim)

        formato_json = validar_argumentos_extras(sys.argv[4:])
        if formato_json is None:
            return 1

        if formato_json:
            resultado_json = {
                "total_posts": len(resultados),
                "posts": [
                    {
                        "id": post[0],
                        "autor_id": post[1],
                        "data": post[2],
                        "curtidas": post[3],
                        "conteudo": post[4]
                    }
                    for post in resultados
                ]
            }

            print(json.dumps(resultado_json, ensure_ascii=False, indent=4))
            return

        print("Quantidade de posts encontrados:", len(resultados))

        for posicao, post in enumerate(resultados, start=1):
            print(f"\nPost {posicao}:")
            print(f"ID: {post[0]}")
            print(f"Autor (ID): {post[1]}")
            print(f"Data: {post[2]}")
            print(f"Curtidas: {post[3]}")
            print(f"Conteúdo: {post[4]}")

    # COMANDO DE TOP SEGUIDOS

    if sys.argv[1].lower() == "top-seguidos":
        if len(sys.argv) < 3:
            print("Uso: python main.py top-seguidos k")
            return 1
        if not sys.argv[2].isdigit():
            print("Erro: Informe um valor inteiro para k.")
            return 1

        quantidade = int(sys.argv[2])
    
        formato_json = validar_argumentos_extras(sys.argv[3:])
        if formato_json is None:
            return 1

        resultado_top = top_seguidos(usuarios, seguidores, quantidade)

        if formato_json:
            resultado_json = []

            for item in resultado_top:
                id_usuario = item[0]
                quantidade_seguidores = item[1]

                for usuario_encontrado in usuarios:
                    if int(usuario_encontrado[0]) == id_usuario:
                        resultado_json.append({
                            "usuario": usuario_encontrado[1],
                            "nome": usuario_encontrado[2],
                            "seguidores": quantidade_seguidores
                        })
                        break

            print(json.dumps(resultado_json, ensure_ascii=False, indent=4))
            return

        print(f"TOP {quantidade} USUÁRIOS COM MAIS SEGUIDORES:")

        for posicao, item in enumerate(resultado_top, start=1):
            id_usuario = item[0]
            quantidade_seguidores = item[1]

            for usuario in usuarios:
                if int(usuario[0]) == id_usuario:
                    print(f"{posicao} - {usuario[1]} " f"({usuario[2]}) | Seguidores: {quantidade_seguidores}")
                    break

    # TOP CURTIDOS

    if sys.argv[1].lower() == "top-curtidos":
        if len(sys.argv) < 3:
            print("Uso: python main.py top-curtidos k")
            return 1
    
        if not sys.argv[2].isdigit():
            print("Erro: Informe um valor inteiro para k.")
            return 1
    
        quantidade = int(sys.argv[2])

        formato_json = validar_argumentos_extras(sys.argv[3:])
        if formato_json is None:
            return 1

        resultado_top = top_curtidos(posts, quantidade)

        if formato_json:
            resultado_json = []

            for post in resultado_top:
                resultado_json.append({
                    "id": post[0],
                    "autor_id": post[1],
                    "data": post[2],
                    "curtidas": post[3],
                    "conteudo": post[4]
                })

            print(json.dumps(resultado_json, ensure_ascii=False, indent=4))
            return

        print(f"TOP {quantidade} POSTS COM MAIS CURTIDAS:")

        for posicao, post in enumerate(resultado_top, start=1):
            print(f"\n{posicao} lugar")
            print(f"Id do post: {post[0]}")
            print(f"Autor (ID): {post[1]}")
            print(f"Data: {post[2]}")
            print(f"Quantidade de curtidas: {post[3]}")
            print(f"Conteúdo: {post[4]}")

    # COMANDO DE RANKING

    if sys.argv[1].lower() == "ranking":
        limite = 20
        formato_json = False
        posicao_argumento = 2

        while posicao_argumento < len(sys.argv):
            argumento = sys.argv[posicao_argumento]

            if argumento == "--json":
                formato_json = True
                posicao_argumento += 1

            elif argumento == "--limite":
                if posicao_argumento + 1 >= len(sys.argv):
                    print("Uso: python main.py ranking [--limite quantidade] [--json]")
                    return 1
                if not sys.argv[posicao_argumento + 1].isdigit() or int(sys.argv[posicao_argumento + 1]) <= 0:
                    print("Erro: O limite deve ser um número inteiro positivo.")
                    return 1

                limite = int(sys.argv[posicao_argumento + 1])
                posicao_argumento += 2

            else:
                print(f"Comando inválido: {argumento}. Digite 'ajuda' para consultar os comandos.")
                return 1

        resultado_ranking = gerar_ranking(usuarios, seguidores, posts, limite)

        if formato_json:
            print(json.dumps([         # Transformando o resultado em formato JSON
                {
                    "usuario": usuario[1],
                    "nome": usuario[2],
                    "seguidores": usuario[3],
                    "curtidas": usuario[4],
                    "engajamento": usuario[5]
                } for usuario in resultado_ranking
            ], ensure_ascii= False, indent=4))   # Formato JSON
            return

        print(f"\nRANKING DOS {limite} USUÁRIOS COM MAIOR ENGAJAMENTO:")

        for posicao, usuario in enumerate(resultado_ranking, start=1):
            print(f"\n{posicao} - {usuario[1]} ({usuario[2]})")
            print(f"Seguidores: {usuario[3]}")
            print(f"Curtidas: {usuario[4]}")
            print(f"Engajamento: {usuario[5]}")

if __name__ == "__main__":
    sys.exit(main()) # Encerrando o programa com o código de saída retornado pela função main()
