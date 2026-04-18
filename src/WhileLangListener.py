# Generated from WhileLang.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .WhileLangParser import WhileLangParser
else:
    from WhileLangParser import WhileLangParser

# This class defines a complete listener for a parse tree produced by WhileLangParser.
class WhileLangListener(ParseTreeListener):

    # Enter a parse tree produced by WhileLangParser#program.
    def enterProgram(self, ctx:WhileLangParser.ProgramContext):
        pass

    # Exit a parse tree produced by WhileLangParser#program.
    def exitProgram(self, ctx:WhileLangParser.ProgramContext):
        pass


    # Enter a parse tree produced by WhileLangParser#DeclStat.
    def enterDeclStat(self, ctx:WhileLangParser.DeclStatContext):
        pass

    # Exit a parse tree produced by WhileLangParser#DeclStat.
    def exitDeclStat(self, ctx:WhileLangParser.DeclStatContext):
        pass


    # Enter a parse tree produced by WhileLangParser#AssignStat.
    def enterAssignStat(self, ctx:WhileLangParser.AssignStatContext):
        pass

    # Exit a parse tree produced by WhileLangParser#AssignStat.
    def exitAssignStat(self, ctx:WhileLangParser.AssignStatContext):
        pass


    # Enter a parse tree produced by WhileLangParser#IfStat.
    def enterIfStat(self, ctx:WhileLangParser.IfStatContext):
        pass

    # Exit a parse tree produced by WhileLangParser#IfStat.
    def exitIfStat(self, ctx:WhileLangParser.IfStatContext):
        pass


    # Enter a parse tree produced by WhileLangParser#WhileStat.
    def enterWhileStat(self, ctx:WhileLangParser.WhileStatContext):
        pass

    # Exit a parse tree produced by WhileLangParser#WhileStat.
    def exitWhileStat(self, ctx:WhileLangParser.WhileStatContext):
        pass


    # Enter a parse tree produced by WhileLangParser#BreakStat.
    def enterBreakStat(self, ctx:WhileLangParser.BreakStatContext):
        pass

    # Exit a parse tree produced by WhileLangParser#BreakStat.
    def exitBreakStat(self, ctx:WhileLangParser.BreakStatContext):
        pass


    # Enter a parse tree produced by WhileLangParser#ContinueStat.
    def enterContinueStat(self, ctx:WhileLangParser.ContinueStatContext):
        pass

    # Exit a parse tree produced by WhileLangParser#ContinueStat.
    def exitContinueStat(self, ctx:WhileLangParser.ContinueStatContext):
        pass


    # Enter a parse tree produced by WhileLangParser#block.
    def enterBlock(self, ctx:WhileLangParser.BlockContext):
        pass

    # Exit a parse tree produced by WhileLangParser#block.
    def exitBlock(self, ctx:WhileLangParser.BlockContext):
        pass


    # Enter a parse tree produced by WhileLangParser#IdExpr.
    def enterIdExpr(self, ctx:WhileLangParser.IdExprContext):
        pass

    # Exit a parse tree produced by WhileLangParser#IdExpr.
    def exitIdExpr(self, ctx:WhileLangParser.IdExprContext):
        pass


    # Enter a parse tree produced by WhileLangParser#MulDiv.
    def enterMulDiv(self, ctx:WhileLangParser.MulDivContext):
        pass

    # Exit a parse tree produced by WhileLangParser#MulDiv.
    def exitMulDiv(self, ctx:WhileLangParser.MulDivContext):
        pass


    # Enter a parse tree produced by WhileLangParser#AddSub.
    def enterAddSub(self, ctx:WhileLangParser.AddSubContext):
        pass

    # Exit a parse tree produced by WhileLangParser#AddSub.
    def exitAddSub(self, ctx:WhileLangParser.AddSubContext):
        pass


    # Enter a parse tree produced by WhileLangParser#Comparison.
    def enterComparison(self, ctx:WhileLangParser.ComparisonContext):
        pass

    # Exit a parse tree produced by WhileLangParser#Comparison.
    def exitComparison(self, ctx:WhileLangParser.ComparisonContext):
        pass


    # Enter a parse tree produced by WhileLangParser#Parens.
    def enterParens(self, ctx:WhileLangParser.ParensContext):
        pass

    # Exit a parse tree produced by WhileLangParser#Parens.
    def exitParens(self, ctx:WhileLangParser.ParensContext):
        pass


    # Enter a parse tree produced by WhileLangParser#IntLit.
    def enterIntLit(self, ctx:WhileLangParser.IntLitContext):
        pass

    # Exit a parse tree produced by WhileLangParser#IntLit.
    def exitIntLit(self, ctx:WhileLangParser.IntLitContext):
        pass


    # Enter a parse tree produced by WhileLangParser#StringLit.
    def enterStringLit(self, ctx:WhileLangParser.StringLitContext):
        pass

    # Exit a parse tree produced by WhileLangParser#StringLit.
    def exitStringLit(self, ctx:WhileLangParser.StringLitContext):
        pass


    # Enter a parse tree produced by WhileLangParser#type.
    def enterType(self, ctx:WhileLangParser.TypeContext):
        pass

    # Exit a parse tree produced by WhileLangParser#type.
    def exitType(self, ctx:WhileLangParser.TypeContext):
        pass



del WhileLangParser