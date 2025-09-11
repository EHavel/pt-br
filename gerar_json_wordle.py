#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para gerar arquivo JSON com palavras para Wordle.
Contém palavra normalizada (sem acentos, minúscula) para comparação e palavra original para exibição.
"""

import json
import re
import os
import unicodedata
from collections import defaultdict
import shutil

def consolidar_palavras():
    # Dicionário para armazenar palavras por tamanho
    palavras_por_tamanho = defaultdict(set)
    
    # Lista de arquivos para processar
    arquivos = [
        'words/conjugações',
        'words/continentes',
        'words/estados-br',
        # 'words/icf',
        'words/lexico',
        'words/paises',
        'words/verbos',
        'words/br-utf8'
    ]
    
    total_palavras = 0
    
    # Processa cada arquivo
    for arquivo in arquivos:
        if os.path.exists(arquivo):
            print(f"Processando {arquivo}...")
            
            if arquivo == 'icf':
                palavras = ler_arquivo_icf(arquivo)
            else:
                palavras = ler_arquivo_palavras(arquivo)
            
            # Adiciona palavras ao dicionário por tamanho
            for palavra in palavras:
                # palavra_normalizada = normalizar_palavra(palavra)
                # if palavra_normalizada:
                tamanho = len(palavra)
                palavras_por_tamanho[tamanho].add(palavra)
            
            print(f"  - {len(palavras)} palavras encontradas em {arquivo}")
            total_palavras += len(palavras)
        else:
            print(f"Arquivo não encontrado: {arquivo}")
    
    # Remove duplicatas e conta palavras únicas
    palavras_unicas = set()
    for tamanho, palavras_set in palavras_por_tamanho.items():
        palavras_unicas.update(palavras_set)
    
    print(f"\nTotal de palavras únicas: {len(palavras_unicas)}")

    return palavras_unicas

def ler_arquivo_palavras(caminho_arquivo):
    """
    Lê um arquivo de palavras e retorna uma lista de palavras válidas.
    """
    palavras = set()
    
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                palavra = linha.strip()
                if palavra and not palavra.startswith('#'):  # Ignora linhas vazias e comentários
                    # Remove caracteres especiais e números
                    palavra_limpa = re.sub(r'[^a-zA-ZÀ-ÿ]', '', palavra)
                    if palavra_limpa and len(palavra_limpa) >= 2:  # Palavras com pelo menos 2 letras
                        palavras.add(palavra_limpa)
    except Exception as e:
        print(f"Erro ao ler {caminho_arquivo}: {e}")
    
    return palavras

def ler_arquivo_icf(caminho_arquivo):
    """
    Lê o arquivo ICF que contém palavras com frequência.
    """
    palavras = set()
    
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(',')
                if len(partes) >= 1:
                    palavra = partes[0].strip()
                    if palavra and not palavra.startswith('#'):
                        palavra_limpa = re.sub(r'[^a-zA-ZÀ-ÿ]', '', palavra)
                        if palavra_limpa and len(palavra_limpa) >= 2:
                            palavras.add(palavra_limpa)
    except Exception as e:
        print(f"Erro ao ler {caminho_arquivo}: {e}")
    
    return palavras

def normalizar_palavra(palavra):
    """
    Normaliza uma palavra removendo acentos e convertendo para minúsculas.
    """
    # Remove acentos
    palavra_sem_acento = unicodedata.normalize('NFD', palavra)
    palavra_sem_acento = ''.join(c for c in palavra_sem_acento if not unicodedata.combining(c))
    
    # Converte para minúsculas e remove espaços extras
    return palavra_sem_acento.lower().strip()

def busca_palavras_inadequadas():
    arquivo = 'words/negativas'
    if not os.path.exists(arquivo):
        print(f"Arquivo não encontrado: {arquivo}")
        return set()
    else:
        print(f"Processando {arquivo}...")
        palavras = ler_arquivo_palavras(arquivo)
        palavras_inadequadas = []
        for palavra in palavras:
            palavras_inadequadas.append(normalizar_palavra(palavra))
        print(f"Palavras inadequadas: {len(palavras_inadequadas)}")
        return palavras_inadequadas

def eh_palavra_adequada(palavra, palavras_inadequadas, tamanho_alvo=5):
    if len(palavra) != tamanho_alvo:
        return False
    
    palavra_normalizada = normalizar_palavra(palavra)    
    if palavra_normalizada in palavras_inadequadas:
        return False
    
    return True

def gerar_json_palavras(tamanho_alvo, palavras_unicas, palavras_inadequadas):
    """
    Gera arquivo JSON com palavras para Wordle.
    """
    if (tamanho_alvo not in range(2, 10)):
        print(f"Tamanho de palavras inválido: {tamanho_alvo}")
        return []
    
    if (len(palavras_unicas) == 0):
        print(f"Nenhuma palavra encontrada para gerar JSON")
        return []
        
    # Dicionário para armazenar palavras por tamanho
    palavras_por_tamanho = defaultdict(set)
    
    for palavra in palavras_unicas:
        if len(palavra) == tamanho_alvo:
            if eh_palavra_adequada(palavra, palavras_inadequadas, tamanho_alvo):
                palavras_por_tamanho[tamanho_alvo].add(palavra)
    
    # Prepara dados para JSON
    palavras_json = []
    palavras_unicas = set()
    
    for tamanho, palavras_set in palavras_por_tamanho.items():
        for palavra in palavras_set:
            palavra_normalizada = normalizar_palavra(palavra)
            if palavra_normalizada not in palavras_unicas:
                palavras_unicas.add(palavra_normalizada)
                palavras_json.append({
                    "normalize": palavra_normalizada,
                    "original": palavra
                })
    
    # Ordena por palavra normalizada
    palavras_json.sort(key=lambda x: x["normalize"])
    
    # Cria estrutura final do JSON
    json_final = {
        "metadata": {
            "total": len(palavras_json),
            "word_size": tamanho_alvo,
            "version": "1.2"
        },
        "words": palavras_json
    }
    
    # Salva arquivo JSON
    nome_arquivo = f"output/pt_br_words_{tamanho_alvo}.json"
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
        json.dump(json_final, arquivo, ensure_ascii=False, indent=2)
    
    print(f"Arquivo JSON criado: {nome_arquivo}")
    print(f"Com um total de palavras: {len(palavras_json)}")
    
    return palavras_json

def main():
    """
    Função principal.
    """
    # Remove pasta output
    if os.path.exists('output'):
        shutil.rmtree('output')
    os.makedirs('output', exist_ok=True)

    print("Consolidando palavras...")
    palavras_unicas = consolidar_palavras()

    print("\nBuscando palavras inadequadas...")
    palavras_inadequadas = busca_palavras_inadequadas()

    print("\nGerando JSON para palavras de 5 letras...")
    gerar_json_palavras(5, palavras_unicas, palavras_inadequadas)
    
    print("\nGerando JSON para palavras de 6 letras...")
    gerar_json_palavras(6, palavras_unicas, palavras_inadequadas)

if __name__ == "__main__":
    main()
