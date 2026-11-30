#!/usr/bin/env python3
"""Substitui {{CHAVE}} e @CHAVE@ pelas variaveis de ambiente conhecidas. Uso: render.py <arquivo> > saida"""
import os, re, sys

MAPA = {  # placeholder -> variavel de ambiente
    'NOME_DONO': 'OWNER_NAME', 'NOME_ASSISTENTE': 'ASSISTANT_NAME', 'IDIOMA': 'LANGUAGE',
    'ID_DONO': 'OWNER_TELEGRAM_ID', 'BELLA_HOME': 'BELLA_HOME', 'FUSO': 'TIMEZONE', 'TMUX_SESSION': 'TMUX_SESSION',
    'BELLA_USER': 'BELLA_USER', 'BELLA_SLUG': 'BELLA_SLUG', 'PORTA': 'MEM_PORT',
}
texto = open(sys.argv[1], encoding='utf-8').read()
for chave, var in MAPA.items():
    v = os.environ.get(var, '')
    texto = texto.replace('{{' + chave + '}}', v).replace('@' + chave + '@', v)
sys.stdout.write(texto)
