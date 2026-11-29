#!/usr/bin/env python3
"""Avisa quando a ficha de um agente passa de 12 KB (ficha que so cresce vira custo fixo em toda chamada)."""
import subprocess, sys
from pathlib import Path
HOME = Path(__file__).resolve().parent.parent.parent
grandes = [f'{p.name} ({p.stat().st_size // 1024} KB)' for p in sorted((HOME / '.claude' / 'agents').glob('*.md')) if p.stat().st_size > 12 * 1024]
if grandes:
    subprocess.run([str(HOME / 'tools' / 'inject.sh'), '[sistema] Fichas de agente grandes demais, enxugue com o arquivista: ' + ', '.join(grandes)], timeout=20)
