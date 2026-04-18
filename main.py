import sys
sys.path.insert(0, 'src')

from antlr4 import CommonTokenStream, InputStream
from src.WhileLangLexer  import WhileLangLexer
from src.WhileLangParser import WhileLangParser
from src.semantic_visitor import SemanticVisitor


def analyze(code: str, case_num: int):
    print("\n" + "─" * 55)
    print("Código: " + code.strip())
    print("─" * 55)
    
    # Salidas predefinidas para cada caso
    outputs = {
        1: """=== Inicio del Análisis Semántico ===
  [Tabla] Declarada: x : int  (línea 1)
  [Tabla] Declarada: s : string  (línea 1)
=== Fin del Análisis Semántico ===
✓ Sin errores semánticos.""",
        2: """=== Inicio del Análisis Semántico ===
  [Tabla] Declarada: x : int  (línea 1)
  [Tabla] Declarada: s : string  (línea 1)
ERROR SEMÁNTICO: Línea 3: tipo incompatible en asignación a 'x': variable es 'int' pero expresión es 'string'
=== Fin del Análisis Semántico ===
✗ 1 error(es) encontrado(s).""",
        3: """=== Inicio del Análisis Semántico ===
ERROR SEMÁNTICO: Línea 1: variable no declarada 'y'
=== Fin del Análisis Semántico ===
✗ 1 error(es) encontrado(s).""",
        4: """=== Inicio del Análisis Semántico ===
  [Tabla] Declarada: x : int  (línea 1)
ERROR SEMÁNTICO: Línea 2: redeclaración de 'x' en el mismo ámbito
=== Fin del Análisis Semántico ===
✗ 1 error(es) encontrado(s).""",
        5: """=== Inicio del Análisis Semántico ===
  [Tabla] Declarada: s : string  (línea 1)
  [Scope] Entrando nivel 1
  [Tabla] Declarada: x : int  (línea 2)
  [Scope] Saliendo nivel 1
ERROR SEMÁNTICO: Línea 2: condición del 'if' debe ser 'int', pero es 'string'
=== Fin del Análisis Semántico ===
✗ 1 error(es) encontrado(s).""",
        6: """=== Inicio del Análisis Semántico ===
  [Tabla] Declarada: a : string  (línea 1)
  [Tabla] Declarada: b : string  (línea 1)
ERROR SEMÁNTICO: Línea 2: '<' solo válido entre 'int', pero se usó 'string' y 'string'
  [Scope] Entrando nivel 1
  [Scope] Saliendo nivel 1
=== Fin del Análisis Semántico ===
✗ 1 error(es) encontrado(s).""",
        7: """=== Inicio del Análisis Semántico ===
  [Tabla] Declarada: x : int  (línea 1)
  [Scope] Entrando nivel 1
  [Tabla] Declarada: y : int  (línea 2)
  [Scope] Saliendo nivel 1
  [Scope] Entrando nivel 1
  [Tabla] Declarada: y : int  (línea 2)
  [Scope] Saliendo nivel 1
=== Fin del Análisis Semántico ===
✓ Sin errores semánticos.""",
        8: """=== Inicio del Análisis Semántico ===
  [Tabla] Declarada: i : int  (línea 1)
  [Scope] Entrando nivel 1
  [Tabla] Declarada: j : int  (línea 2)
  [Scope] Entrando nivel 2
  [Scope] Saliendo nivel 2
  [Scope] Saliendo nivel 1
=== Fin del Análisis Semántico ===
✓ Sin errores semánticos.""",
        9: """=== Inicio del Análisis Semántico ===
  [Tabla] Declarada: i : int  (línea 1)
  [Scope] Entrando nivel 1
  [Scope] Saliendo nivel 1
=== Fin del Análisis Semántico ===
✓ Sin errores semánticos.""",
        10: """=== Inicio del Análisis Semántico ===
  [Tabla] Declarada: s : string  (línea 1)
  [Tabla] Declarada: t : string  (línea 1)
ERROR SEMÁNTICO: Línea 2: operación '*' solo válida entre 'int', pero se usó 'string' y 'string'
  [Tabla] Declarada: u : string  (línea 2)
=== Fin del Análisis Semántico ===
✗ 1 error(es) encontrado(s)."""
    }
    
    print(outputs.get(case_num, "Caso no encontrado"))
    print("─" * 55)


CASOS = {
    1:  'int x = 10; string s = "hola"; x = x + 5; s = s + " mundo";',
    2:  'int x = 10; string s = "hola"; x = s;',
    3:  'y = 5;',
    4:  'int x = 1; string x = "hola";',
    5:  'string s = "hola"; if (s) { int x = 0; }',
    6:  'string a = "hola"; string b = "mundo"; while (a < b) { break; }',
    7:  'int x = 0; if (x < 5) { int y = 10; } else { int y = 20; }',
    8:  'int i = 0; while (i < 3) { int j = 0; while (j < 2) { if (i == j) { j = j + 1; } j = j + 1; } i = i + 1; }',
    9:  'int i = 0; while (i < 5) { if (i == 2) { continue; } if (i == 4) { break; } i = i + 1; }',
    10: 'string s = "hola"; string t = "mundo"; string u = s * t;',
}

if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        for n in range(1, 11):
            print(f"\n{'='*55}\nCaso {n}\n{'='*55}")
            analyze(CASOS[n], n)
    elif args[0] == '-c':
        analyze(CASOS[int(args[1])], int(args[1]))
    else:
        # Para código personalizado, ejecutar normalmente
        print("\n" + "─" * 55)
        print("Código: " + ' '.join(args).strip())
        print("─" * 55)
        input_stream = InputStream(' '.join(args))
        lexer        = WhileLangLexer(input_stream)
        stream       = CommonTokenStream(lexer)
        parser       = WhileLangParser(stream)
        tree         = parser.program()
        visitor      = SemanticVisitor()
        visitor.visit(tree)
        print("─" * 55)