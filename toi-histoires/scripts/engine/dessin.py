"""Employer Pycairo ou, en l'absence des en-têtes de compilation, Cairo via CFFI."""
try:
    import cairo
except ImportError:
    import cairocffi as cairo
