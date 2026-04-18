# Generated from WhileLang.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .WhileLangParser import WhileLangParser
else:
    from WhileLangParser import WhileLangParser

# This class defines a complete generic visitor for a parse tree produced by WhileLangParser.

class WhileLangVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by WhileLangParser#program.
    def visitProgram(self, ctx:WhileLangParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#DeclStat.
    def visitDeclStat(self, ctx:WhileLangParser.DeclStatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#AssignStat.
    def visitAssignStat(self, ctx:WhileLangParser.AssignStatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#IfStat.
    def visitIfStat(self, ctx:WhileLangParser.IfStatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#WhileStat.
    def visitWhileStat(self, ctx:WhileLangParser.WhileStatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#BreakStat.
    def visitBreakStat(self, ctx:WhileLangParser.BreakStatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#ContinueStat.
    def visitContinueStat(self, ctx:WhileLangParser.ContinueStatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#block.
    def visitBlock(self, ctx:WhileLangParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#IdExpr.
    def visitIdExpr(self, ctx:WhileLangParser.IdExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#MulDiv.
    def visitMulDiv(self, ctx:WhileLangParser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#AddSub.
    def visitAddSub(self, ctx:WhileLangParser.AddSubContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#Comparison.
    def visitComparison(self, ctx:WhileLangParser.ComparisonContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#Parens.
    def visitParens(self, ctx:WhileLangParser.ParensContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#IntLit.
    def visitIntLit(self, ctx:WhileLangParser.IntLitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#StringLit.
    def visitStringLit(self, ctx:WhileLangParser.StringLitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by WhileLangParser#type.
    def visitType(self, ctx:WhileLangParser.TypeContext):
        return self.visitChildren(ctx)



del WhileLangParser