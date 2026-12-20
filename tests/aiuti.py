"""Caricamento degli script come moduli, per i test."""
import importlib.util, os

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def script(nome):
    p = os.path.join(RADICE, 'scripts', f'{nome}.py')
    spec = importlib.util.spec_from_file_location(nome, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
