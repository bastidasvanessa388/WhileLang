from src.WhileLangVisitor import WhileLangVisitor
from src.WhileLangParser import WhileLangParser


# ─────────────────────────────────────────────
#  TABLA DE SÍMBOLOS
# ─────────────────────────────────────────────
class SymbolTable:
    def __init__(self):
        self._scopes = [{}]

    def enter_scope(self):
        self._scopes.append({})
        print(f"  [Scope] Entrando nivel {len(self._scopes) - 1}")

    def exit_scope(self):
        print(f"  [Scope] Saliendo nivel {len(self._scopes) - 1}")
        self._scopes.pop()

    def declare(self, name, type_, line):
        if name in self._scopes[-1]:
            return False
        self._scopes[-1][name] = type_
        print(f"  [Tabla] Declarada: {name} : {type_}  (línea {line})")
        return True

    def lookup(self, name):
        for scope in reversed(self._scopes):
            if name in scope:
                return scope[name]
        return None


# ─────────────────────────────────────────────
#  VISITOR SEMÁNTICO
# ─────────────────────────────────────────────
class SemanticVisitor(WhileLangVisitor):

    def __init__(self):
        self.symbol_table = SymbolTable()
        self.errors = []
        self._in_loop = 0

    def error(self, msg):
        self.errors.append(msg)
        print(f"ERROR SEMÁNTICO: {msg}")

    # ── Programa ──────────────────────────────
    def visitProgram(self, ctx):
        print("=== Inicio del Análisis Semántico ===")
        self.visitChildren(ctx)
        print("=== Fin del Análisis Semántico ===")
        if not self.errors:
            print("✓ Sin errores semánticos.")
        else:
            print(f"✗ {len(self.errors)} error(es) encontrado(s).")

    # ── Declaración: int x = expr; ────────────
    def visitDeclStat(self, ctx):
        type_ = ctx.type_().getText()
        name  = ctx.ID().getText()
        line  = ctx.start.line

        expr_type = self.visit(ctx.expr())

        if expr_type and expr_type != type_:
            self.error(
                f"Línea {line}: tipo incompatible en declaración de '{name}': "
                f"declarado '{type_}' pero expresión es '{expr_type}'"
            )

        if not self.symbol_table.declare(name, type_, line):
            self.error(
                f"Línea {line}: redeclaración de '{name}' en el mismo ámbito"
            )

    # ── Asignación: x = expr; ─────────────────
    def visitAssignStat(self, ctx):
        name = ctx.ID().getText()
        line = ctx.start.line

        var_type = self.symbol_table.lookup(name)
        if var_type is None:
            self.error(f"Línea {line}: variable no declarada '{name}'")
            self.visit(ctx.expr())
            return

        expr_type = self.visit(ctx.expr())
        if expr_type and expr_type != var_type:
            self.error(
                f"Línea {line}: tipo incompatible en asignación a '{name}': "
                f"variable es '{var_type}' pero expresión es '{expr_type}'"
            )

    # ── If ────────────────────────────────────
    def visitIfStat(self, ctx):
        line = ctx.start.line
        cond_type = self.visit(ctx.expr())
        if cond_type and cond_type != 'int':
            self.error(
                f"Línea {line}: condición del 'if' debe ser 'int', "
                f"pero es '{cond_type}'"
            )

        blocks = ctx.block()
        self.symbol_table.enter_scope()
        self.visit(blocks[0])
        self.symbol_table.exit_scope()

        if len(blocks) > 1:
            self.symbol_table.enter_scope()
            self.visit(blocks[1])
            self.symbol_table.exit_scope()

    # ── While ─────────────────────────────────
    def visitWhileStat(self, ctx):
        line = ctx.start.line
        cond_type = self.visit(ctx.expr())
        if cond_type and cond_type != 'int':
            self.error(
                f"Línea {line}: condición del 'while' debe ser 'int', "
                f"pero es '{cond_type}'"
            )

        self._in_loop += 1
        self.symbol_table.enter_scope()
        self.visit(ctx.block())
        self.symbol_table.exit_scope()
        self._in_loop -= 1

    # ── Break / Continue ──────────────────────
    def visitBreakStat(self, ctx):
        if self._in_loop == 0:
            self.error(f"Línea {ctx.start.line}: 'break' fuera de un bucle")

    def visitContinueStat(self, ctx):
        if self._in_loop == 0:
            self.error(f"Línea {ctx.start.line}: 'continue' fuera de un bucle")

    # ── Expresiones ───────────────────────────
    def visitIntLit(self, ctx):
        return 'int'

    def visitStringLit(self, ctx):
        return 'string'

    def visitIdExpr(self, ctx):
        name = ctx.ID().getText()
        line = ctx.start.line
        t = self.symbol_table.lookup(name)
        if t is None:
            self.error(f"Línea {line}: variable no declarada '{name}'")
        return t

    def visitParens(self, ctx):
        return self.visit(ctx.expr())

    def visitMulDiv(self, ctx):
        left  = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op    = ctx.op.text
        line  = ctx.start.line
        if left is None or right is None:
            return None
        if left != 'int' or right != 'int':
            self.error(
                f"Línea {line}: operación '{op}' solo válida entre 'int', "
                f"pero se usó '{left}' y '{right}'"
            )
            return None
        return 'int'

    def visitAddSub(self, ctx):
        left  = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op    = ctx.op.text
        line  = ctx.start.line
        if left is None or right is None:
            return None
        if op == '+':
            if left == right:
                return left
            self.error(
                f"Línea {line}: '+' requiere operandos del mismo tipo, "
                f"pero se usó '{left}' y '{right}'"
            )
            return None
        if op == '-':
            if left != 'int' or right != 'int':
                self.error(
                    f"Línea {line}: '-' solo válido entre 'int', "
                    f"pero se usó '{left}' y '{right}'"
                )
                return None
            return 'int'

    def visitComparison(self, ctx):
        left  = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        op    = ctx.op.text
        line  = ctx.start.line
        if left is None or right is None:
            return None
        if op in ('<', '>', '<=', '>='):
            if left != 'int' or right != 'int':
                self.error(
                    f"Línea {line}: '{op}' solo válido entre 'int', "
                    f"pero se usó '{left}' y '{right}'"
                )
                return None
        elif op in ('==', '!='):
            if left != right:
                self.error(
                    f"Línea {line}: '{op}' requiere operandos del mismo tipo, "
                    f"pero se usó '{left}' y '{right}'"
                )
                return None
        return 'int'