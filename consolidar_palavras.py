#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para consolidar todas as palavras dos arquivos em um único arquivo de referência para Wordle.
Remove duplicatas, normaliza acentos e organiza por tamanho.
"""

import os
import re
import unicodedata
from collections import defaultdict

def normalizar_palavra(palavra):
    """
    Normaliza uma palavra removendo acentos e convertendo para minúsculas.
    """
    # Remove acentos
    palavra_sem_acento = unicodedata.normalize('NFD', palavra)
    palavra_sem_acento = ''.join(c for c in palavra_sem_acento if not unicodedata.combining(c))
    
    # Converte para minúsculas e remove espaços extras
    return palavra_sem_acento.lower().strip()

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

def main():
    """
    Função principal que consolida todas as palavras.
    """
    print("Iniciando consolidação de palavras...")
    
    # Dicionário para armazenar palavras por tamanho
    palavras_por_tamanho = defaultdict(set)
    
    # Lista de arquivos para processar
    arquivos = [
        'lexico',
        'conjugações',
        'listas/estados-br',
        'listas/municipios-br',
        'listas/negativas',
        'listas/paises',
        'listas/verbos',
        'listas/continentes'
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
                palavra_normalizada = normalizar_palavra(palavra)
                if palavra_normalizada:
                    tamanho = len(palavra_normalizada)
                    palavras_por_tamanho[tamanho].add(palavra_normalizada)
            
            print(f"  - {len(palavras)} palavras encontradas em {arquivo}")
            total_palavras += len(palavras)
        else:
            print(f"Arquivo não encontrado: {arquivo}")
    
    # Remove duplicatas e conta palavras únicas
    palavras_unicas = set()
    for tamanho, palavras_set in palavras_por_tamanho.items():
        palavras_unicas.update(palavras_set)
    
    print(f"\nTotal de palavras únicas: {len(palavras_unicas)}")
    
    # Salva palavras organizadas por tamanho
    with open('palavras_wordle.txt', 'w', encoding='utf-8') as arquivo_saida:
        arquivo_saida.write("# Arquivo consolidado de palavras para Wordle\n")
        arquivo_saida.write(f"# Total de palavras únicas: {len(palavras_unicas)}\n")
        arquivo_saida.write("# Organizado por tamanho da palavra\n\n")
        
        # Ordena por tamanho da palavra
        for tamanho in sorted(palavras_por_tamanho.keys()):
            palavras_tamanho = sorted(palavras_por_tamanho[tamanho])
            arquivo_saida.write(f"# Palavras com {tamanho} letras ({len(palavras_tamanho)} palavras)\n")
            for palavra in palavras_tamanho:
                arquivo_saida.write(f"{palavra}\n")
            arquivo_saida.write("\n")
    
    # Salva também uma versão simples com todas as palavras
    with open('todas_palavras.txt', 'w', encoding='utf-8') as arquivo_simples:
        for palavra in sorted(palavras_unicas):
            arquivo_simples.write(f"{palavra}\n")
    
    # Estatísticas
    print("\nEstatísticas por tamanho:")
    for tamanho in sorted(palavras_por_tamanho.keys()):
        count = len(palavras_por_tamanho[tamanho])
        print(f"  {tamanho} letras: {count} palavras")
    
    print(f"\nArquivos criados:")
    print(f"  - palavras_wordle.txt: Palavras organizadas por tamanho")
    print(f"  - todas_palavras.txt: Lista simples de todas as palavras")
    
    # Sugestões para Wordle
    print(f"\nSugestões para Wordle:")
    if 5 in palavras_por_tamanho:
        palavras_5_letras = list(palavras_por_tamanho[5])[:10]
        print(f"  Palavras de 5 letras (primeiras 10): {', '.join(palavras_5_letras)}")

if __name__ == "__main__":
    main()
