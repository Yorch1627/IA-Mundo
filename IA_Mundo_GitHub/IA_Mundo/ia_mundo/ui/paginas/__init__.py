"""Secciones de la aplicación."""

from ia_mundo.ui.paginas.inicio import PaginaInicio
from ia_mundo.ui.paginas.glosario import PaginaGlosario
from ia_mundo.ui.paginas.antecedentes import PaginaAntecedentes
from ia_mundo.ui.paginas.linea import PaginaLinea
from ia_mundo.ui.paginas.tipos import PaginaTipos
from ia_mundo.ui.paginas.algoritmos import PaginaAlgoritmos
from ia_mundo.ui.paginas.diccionario import PaginaDiccionario
from ia_mundo.ui.paginas.clasificador import PaginaClasificador
from ia_mundo.ui.paginas.cnn import PaginaCNN
from ia_mundo.ui.paginas.examen import PaginaExamen
from ia_mundo.ui.paginas.quiz import PaginaQuiz
from ia_mundo.ui.paginas.simulador import PaginaSimulador
from ia_mundo.ui.paginas.ensayo import PaginaEnsayo
from ia_mundo.ui.paginas.problematica import PaginaProblematica

PAGINAS = {"inicio": PaginaInicio,
           "glosario": PaginaGlosario,
           "antecedentes": PaginaAntecedentes,
           "linea": PaginaLinea,
           "tipos": PaginaTipos,
           "algoritmos": PaginaAlgoritmos,
           "diccionario": PaginaDiccionario,
           "clasificador": PaginaClasificador,
           "cnn": PaginaCNN,
           "examen": PaginaExamen,
           "quiz": PaginaQuiz,
           "simulador": PaginaSimulador,
           "ensayo": PaginaEnsayo,
           "problematica": PaginaProblematica}
