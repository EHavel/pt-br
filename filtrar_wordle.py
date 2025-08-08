#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para filtrar palavras adequadas para Wordle.
Remove palavras muito raras, nomes próprios, e palavras inadequadas.
"""

import re
import unicodedata

def normalizar_palavra(palavra):
    """
    Normaliza uma palavra removendo acentos e convertendo para minúsculas.
    """
    palavra_sem_acento = unicodedata.normalize('NFD', palavra)
    palavra_sem_acento = ''.join(c for c in palavra_sem_acento if not unicodedata.combining(c))
    return palavra_sem_acento.lower().strip()

def eh_palavra_adequada(palavra, tamanho_alvo=5):
    """
    Verifica se uma palavra é adequada para Wordle.
    """
    # Só processa palavras do tamanho alvo
    if len(palavra) != tamanho_alvo:
        return False
    
    # Remove palavras que começam com maiúscula (nomes próprios)
    if palavra[0].isupper():
        return False
    
    # Remove palavras com caracteres especiais
    if not re.match(r'^[a-z]+$', palavra):
        return False
    
    # Lista de palavras inadequadas para Wordle
    palavras_inadequadas = {
        # Palavras ofensivas ou inadequadas
        'aborto', 'anal', 'anus', 'ariano', 'arrombada', 'arrombadas', 'arrombado',
        'babaca', 'bacurinha', 'bagre', 'baitola', 'bastardo', 'bellend', 'bestial',
        'bestialidade', 'bicha', 'bichano', 'bichanos', 'bichas', 'bichona', 'bilau',
        'biscate', 'bissexual', 'bixa', 'boceta', 'boiola', 'bolcinha', 'bollok',
        'bolsinha', 'boquete', 'boqueteira', 'boqueteiro', 'boquetera', 'boquetero',
        'boquetes', 'bosta', 'braulio', 'brecheca', 'broxa', 'bucefula', 'buceta',
        'bucetao', 'bucetas', 'bucetasso', 'bucetinha', 'bucetinhas', 'bucetonas',
        'bumbum', 'bunda', 'burra', 'burro', 'cabrao', 'cacetada', 'cacete',
        'cachuleta', 'cadela', 'cadelas', 'cagalhao', 'cagando', 'cagao', 'cagar',
        'camisinha', 'carai', 'caraio', 'caralha', 'caralho', 'caralhudo', 'cassete',
        'cequelada', 'cequelado', 'chalerinha', 'chatico', 'chavasca', 'checheca',
        'chereca', 'chibio', 'chimbica', 'chochota', 'chupada', 'chupador', 'chupadora',
        'chupando', 'chupar', 'chupeta', 'chupetinha', 'chupou', 'clitoris', 'clitoris',
        'cobicoso', 'cocaina', 'coco', 'cocozinho', 'coito', 'colhoes', 'corno',
        'crack', 'cretino', 'cu', 'cuecao',
        
        # Palavras muito raras ou técnicas
        'aa', 'ah', 'ai', 'al', 'ao', 'ar', 'as', 'at', 'au', 'az', 'ba', 'be', 'bi',
        'ca', 'cd', 'ce', 'ci', 'co', 'cs', 'ct', 'cu', 'da', 'de', 'di', 'do', 'ds',
        'du', 'ea', 'eh', 'ei', 'el', 'em', 'en', 'eo', 'er', 'es', 'et', 'eu', 'fa',
        'fe', 'fi', 'fo', 'fu', 'ga', 'ge', 'gi', 'go', 'gu', 'ha', 'he', 'hi', 'ho',
        'ia', 'id', 'ie', 'ii', 'il', 'im', 'in', 'io', 'ir', 'is', 'it', 'iu', 'ja',
        'je', 'ji', 'jo', 'ju', 'ka', 'ke', 'ki', 'ko', 'ku', 'la', 'le', 'li', 'lo',
        'lu', 'ma', 'me', 'mi', 'mo', 'mu', 'na', 'ne', 'ni', 'no', 'nu', 'oa', 'ob',
        'oc', 'od', 'oe', 'of', 'og', 'oh', 'oi', 'oj', 'ok', 'ol', 'om', 'on', 'oo',
        'op', 'oq', 'or', 'os', 'ot', 'ou', 'ov', 'ow', 'ox', 'oy', 'oz', 'pa', 'pe',
        'pi', 'po', 'pu', 'qa', 'qe', 'qi', 'qo', 'qu', 'ra', 're', 'ri', 'ro', 'ru',
        'sa', 'se', 'si', 'so', 'su', 'ta', 'te', 'ti', 'to', 'tu', 'ua', 'ub', 'uc',
        'ud', 'ue', 'uf', 'ug', 'uh', 'ui', 'uj', 'uk', 'ul', 'um', 'un', 'uo', 'up',
        'uq', 'ur', 'us', 'ut', 'uu', 'uv', 'uw', 'ux', 'uy', 'uz', 'va', 've', 'vi',
        'vo', 'vu', 'wa', 'we', 'wi', 'wo', 'wu', 'xa', 'xe', 'xi', 'xo', 'xu', 'ya',
        'ye', 'yi', 'yo', 'yu', 'za', 'ze', 'zi', 'zo', 'zu'
    }
    
    palavra_normalizada = normalizar_palavra(palavra)
    
    # Remove palavras inadequadas
    if palavra_normalizada in palavras_inadequadas:
        return False
    
    # Remove palavras com muitas consoantes seguidas (muito raras)
    if re.search(r'[bcdfghjklmnpqrstvwxyz]{4,}', palavra_normalizada):
        return False
    
    # Remove palavras com muitas vogais seguidas (muito raras)
    if re.search(r'[aeiou]{4,}', palavra_normalizada):
        return False
    
    # Remove palavras que terminam com consoantes muito raras
    consoantes_raras_final = ['q', 'w', 'x', 'z']
    if palavra_normalizada[-1] in consoantes_raras_final:
        return False
    
    return True

def filtrar_palavras_wordle(arquivo_entrada, arquivo_saida, tamanho_alvo=5):
    """
    Filtra palavras adequadas para Wordle.
    """
    palavras_filtradas = []
    
    with open(arquivo_entrada, 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            palavra = linha.strip()
            if palavra and not palavra.startswith('#'):
                if eh_palavra_adequada(palavra, tamanho_alvo):
                    palavras_filtradas.append(palavra.lower())
    
    # Remove duplicatas e ordena
    palavras_filtradas = sorted(list(set(palavras_filtradas)))
    
    # Salva palavras filtradas
    with open(arquivo_saida, 'w', encoding='utf-8') as arquivo:
        arquivo.write(f"# Palavras de {tamanho_alvo} letras adequadas para Wordle\n")
        arquivo.write(f"# Total: {len(palavras_filtradas)} palavras\n\n")
        for palavra in palavras_filtradas:
            arquivo.write(f"{palavra}\n")
    
    return palavras_filtradas

def main():
    """
    Função principal.
    """
    print("Filtrando palavras adequadas para Wordle...")
    
    # Filtra palavras de 5 letras (padrão do Wordle)
    palavras_5_letras = filtrar_palavras_wordle('todas_palavras.txt', 'wordle_5_letras.txt', 5)
    
    print(f"Palavras de 5 letras adequadas para Wordle: {len(palavras_5_letras)}")
    
    # Mostra algumas sugestões
    print("\nPrimeiras 20 palavras de 5 letras:")
    for i, palavra in enumerate(palavras_5_letras[:20]):
        print(f"  {i+1:2d}. {palavra}")
    
    # Filtra também palavras de 6 letras (para variações do Wordle)
    palavras_6_letras = filtrar_palavras_wordle('todas_palavras.txt', 'wordle_6_letras.txt', 6)
    
    print(f"\nPalavras de 6 letras adequadas para Wordle: {len(palavras_6_letras)}")
    
    print(f"\nArquivos criados:")
    print(f"  - wordle_5_letras.txt: {len(palavras_5_letras)} palavras de 5 letras")
    print(f"  - wordle_6_letras.txt: {len(palavras_6_letras)} palavras de 6 letras")

if __name__ == "__main__":
    main()
