#!/usr/bin/env python3
"""Comprueba juegos/catalogo.json antes de publicarlo:  python3 juegos/validar.py

Las apps se saltan un juego mal escrito, así que aquí se avisa antes de que desaparezca sin más.
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
WEB = 'https://cesarheredero.github.io/juegos/'


def errores(catalogo):
    if catalogo.get('format') != 1:
        yield 'format tiene que ser 1 (las apps publicadas solo entienden ese)'
    vistos = set()
    for i, j in enumerate(catalogo.get('games', [])):
        quien = j.get('id') or f'juego {i + 1}'
        for campo in ('id', 'bundleId'):
            if j.get(campo) in vistos:
                yield f'{quien}: {campo} repetido'
            vistos.add(j.get(campo))
        if not re.fullmatch(r'[a-z0-9-]+', j.get('id', '')):
            yield f'{quien}: id solo admite minúsculas, números y guiones'
        if not re.fullmatch(r'[\w-]+(\.[\w-]+)+', j.get('bundleId', '')):
            yield f'{quien}: bundleId no válido'
        if not re.fullmatch(r'#[0-9A-Fa-f]{6}', j.get('color', '')):
            yield f'{quien}: color no válido (#RRGGBB)'
        icono = j.get('icon', '')
        if not icono.startswith(WEB):
            yield f'{quien}: el icono tiene que estar en {WEB}'
        elif not os.path.isfile(os.path.join(AQUI, icono[len(WEB):])):
            yield f'{quien}: falta el archivo {icono[len(WEB):]}'
        for campo in ('name', 'tagline'):
            for idioma in ('en', 'es'):
                if not j.get(campo, {}).get(idioma):
                    yield f'{quien}: falta {campo}.{idioma}'
        tiendas = j.get('stores', {})
        ios, android = tiendas.get('ios'), tiendas.get('android')
        if ios and not re.fullmatch(r'\d+', str(ios.get('appId', ''))):
            yield f'{quien}: stores.ios.appId tiene que ser el Apple ID (solo números)'
        if android and not re.fullmatch(r'\w+(\.\w+)+', android.get('packageName', '')):
            yield f'{quien}: stores.android.packageName no válido'
        if not ios and not android:
            yield f'{quien}: no está en ninguna tienda; se añade cuando se publique'


if __name__ == '__main__':
    with open(os.path.join(AQUI, 'catalogo.json'), encoding='utf-8') as f:
        lista = list(errores(json.load(f)))
    print('\n'.join(lista) or 'Catálogo correcto')
    sys.exit(1 if lista else 0)
