# Generated from SimpleSQL.g4 by ANTLR 4.9.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO


def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\3\27")
        buf.write("[\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7\4\b")
        buf.write("\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\3\2\3\2\3\2\3\3")
        buf.write("\3\3\3\3\3\3\3\3\7\3!\n\3\f\3\16\3$\13\3\3\3\5\3\'\n\3")
        buf.write("\3\3\5\3*\n\3\3\3\5\3-\n\3\3\4\3\4\3\4\3\4\7\4\63\n\4")
        buf.write("\f\4\16\4\66\13\4\5\48\n\4\3\5\3\5\5\5<\n\5\3\5\3\5\3")
        buf.write("\6\3\6\3\7\3\7\3\7\3\7\3\7\3\b\3\b\3\b\3\t\3\t\3\t\3\t")
        buf.write("\3\t\3\t\3\t\3\t\5\tR\n\t\3\n\3\n\3\13\3\13\3\f\3\f\3")
        buf.write("\f\3\f\2\2\r\2\4\6\b\n\f\16\20\22\24\26\2\4\3\2\t\16\3")
        buf.write("\2\24\25\2W\2\30\3\2\2\2\4\33\3\2\2\2\6\67\3\2\2\2\b;")
        buf.write("\3\2\2\2\n?\3\2\2\2\fA\3\2\2\2\16F\3\2\2\2\20Q\3\2\2\2")
        buf.write("\22S\3\2\2\2\24U\3\2\2\2\26W\3\2\2\2\30\31\5\4\3\2\31")
        buf.write("\32\7\2\2\3\32\3\3\2\2\2\33\34\7\3\2\2\34\35\5\6\4\2\35")
        buf.write("\36\7\4\2\2\36\"\5\n\6\2\37!\5\f\7\2 \37\3\2\2\2!$\3\2")
        buf.write("\2\2\" \3\2\2\2\"#\3\2\2\2#&\3\2\2\2$\"\3\2\2\2%\'\5\16")
        buf.write("\b\2&%\3\2\2\2&\'\3\2\2\2\')\3\2\2\2(*\5\26\f\2)(\3\2")
        buf.write("\2\2)*\3\2\2\2*,\3\2\2\2+-\7\22\2\2,+\3\2\2\2,-\3\2\2")
        buf.write("\2-\5\3\2\2\2.8\7\17\2\2/\64\5\b\5\2\60\61\7\20\2\2\61")
        buf.write("\63\5\b\5\2\62\60\3\2\2\2\63\66\3\2\2\2\64\62\3\2\2\2")
        buf.write("\64\65\3\2\2\2\658\3\2\2\2\66\64\3\2\2\2\67.\3\2\2\2\67")
        buf.write("/\3\2\2\28\7\3\2\2\29:\7\23\2\2:<\7\21\2\2;9\3\2\2\2;")
        buf.write("<\3\2\2\2<=\3\2\2\2=>\7\23\2\2>\t\3\2\2\2?@\7\23\2\2@")
        buf.write("\13\3\2\2\2AB\7\6\2\2BC\5\n\6\2CD\7\7\2\2DE\5\20\t\2E")
        buf.write("\r\3\2\2\2FG\7\5\2\2GH\5\20\t\2H\17\3\2\2\2IJ\5\b\5\2")
        buf.write("JK\5\22\n\2KL\5\24\13\2LR\3\2\2\2MN\5\b\5\2NO\7\t\2\2")
        buf.write("OP\5\b\5\2PR\3\2\2\2QI\3\2\2\2QM\3\2\2\2R\21\3\2\2\2S")
        buf.write("T\t\2\2\2T\23\3\2\2\2UV\t\3\2\2V\25\3\2\2\2WX\7\b\2\2")
        buf.write("XY\7\24\2\2Y\27\3\2\2\2\n\"&),\64\67;Q")
        return buf.getvalue()


class SimpleSQLParser ( Parser ):

    grammarFileName = "SimpleSQL.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'='", "'>'", 
                     "'<'", "'>='", "'<='", "<INVALID>", "'*'", "','", "'.'", 
                     "';'" ]

    symbolicNames = [ "<INVALID>", "SELECT", "FROM", "WHERE", "JOIN", "ON", 
                      "LIMIT", "EQUALS", "GT", "LT", "GTE", "LTE", "NOT_EQUALS", 
                      "STAR", "COMMA", "DOT", "SEMICOLON", "IDENTIFIER", 
                      "NUMBER", "STRING", "WS", "COMMENT" ]

    RULE_sqlStatement = 0
    RULE_selectStatement = 1
    RULE_columnList = 2
    RULE_columnName = 3
    RULE_tableName = 4
    RULE_joinClause = 5
    RULE_whereClause = 6
    RULE_condition = 7
    RULE_operator = 8
    RULE_value = 9
    RULE_limitClause = 10

    ruleNames =  [ "sqlStatement", "selectStatement", "columnList", "columnName", 
                   "tableName", "joinClause", "whereClause", "condition", 
                   "operator", "value", "limitClause" ]

    EOF = Token.EOF
    SELECT=1
    FROM=2
    WHERE=3
    JOIN=4
    ON=5
    LIMIT=6
    EQUALS=7
    GT=8
    LT=9
    GTE=10
    LTE=11
    NOT_EQUALS=12
    STAR=13
    COMMA=14
    DOT=15
    SEMICOLON=16
    IDENTIFIER=17
    NUMBER=18
    STRING=19
    WS=20
    COMMENT=21

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class SqlStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def selectStatement(self):
            return self.getTypedRuleContext(SimpleSQLParser.SelectStatementContext,0)


        def EOF(self):
            return self.getToken(SimpleSQLParser.EOF, 0)

        def getRuleIndex(self):
            return SimpleSQLParser.RULE_sqlStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSqlStatement" ):
                listener.enterSqlStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSqlStatement" ):
                listener.exitSqlStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSqlStatement" ):
                return visitor.visitSqlStatement(self)
            else:
                return visitor.visitChildren(self)




    def sqlStatement(self):

        localctx = SimpleSQLParser.SqlStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_sqlStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 22
            self.selectStatement()
            self.state = 23
            self.match(SimpleSQLParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SelectStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def SELECT(self):
            return self.getToken(SimpleSQLParser.SELECT, 0)

        def columnList(self):
            return self.getTypedRuleContext(SimpleSQLParser.ColumnListContext,0)


        def FROM(self):
            return self.getToken(SimpleSQLParser.FROM, 0)

        def tableName(self):
            return self.getTypedRuleContext(SimpleSQLParser.TableNameContext,0)


        def joinClause(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SimpleSQLParser.JoinClauseContext)
            else:
                return self.getTypedRuleContext(SimpleSQLParser.JoinClauseContext,i)


        def whereClause(self):
            return self.getTypedRuleContext(SimpleSQLParser.WhereClauseContext,0)


        def limitClause(self):
            return self.getTypedRuleContext(SimpleSQLParser.LimitClauseContext,0)


        def SEMICOLON(self):
            return self.getToken(SimpleSQLParser.SEMICOLON, 0)

        def getRuleIndex(self):
            return SimpleSQLParser.RULE_selectStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSelectStatement" ):
                listener.enterSelectStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSelectStatement" ):
                listener.exitSelectStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSelectStatement" ):
                return visitor.visitSelectStatement(self)
            else:
                return visitor.visitChildren(self)




    def selectStatement(self):

        localctx = SimpleSQLParser.SelectStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_selectStatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 25
            self.match(SimpleSQLParser.SELECT)
            self.state = 26
            self.columnList()
            self.state = 27
            self.match(SimpleSQLParser.FROM)
            self.state = 28
            self.tableName()
            self.state = 32
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==SimpleSQLParser.JOIN:
                self.state = 29
                self.joinClause()
                self.state = 34
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 36
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==SimpleSQLParser.WHERE:
                self.state = 35
                self.whereClause()


            self.state = 39
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==SimpleSQLParser.LIMIT:
                self.state = 38
                self.limitClause()


            self.state = 42
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==SimpleSQLParser.SEMICOLON:
                self.state = 41
                self.match(SimpleSQLParser.SEMICOLON)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ColumnListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return SimpleSQLParser.RULE_columnList

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class SelectColumnsContext(ColumnListContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a SimpleSQLParser.ColumnListContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def columnName(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SimpleSQLParser.ColumnNameContext)
            else:
                return self.getTypedRuleContext(SimpleSQLParser.ColumnNameContext,i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(SimpleSQLParser.COMMA)
            else:
                return self.getToken(SimpleSQLParser.COMMA, i)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSelectColumns" ):
                listener.enterSelectColumns(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSelectColumns" ):
                listener.exitSelectColumns(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSelectColumns" ):
                return visitor.visitSelectColumns(self)
            else:
                return visitor.visitChildren(self)


    class SelectAllContext(ColumnListContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a SimpleSQLParser.ColumnListContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STAR(self):
            return self.getToken(SimpleSQLParser.STAR, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSelectAll" ):
                listener.enterSelectAll(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSelectAll" ):
                listener.exitSelectAll(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSelectAll" ):
                return visitor.visitSelectAll(self)
            else:
                return visitor.visitChildren(self)



    def columnList(self):

        localctx = SimpleSQLParser.ColumnListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_columnList)
        self._la = 0 # Token type
        try:
            self.state = 53
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [SimpleSQLParser.STAR]:
                localctx = SimpleSQLParser.SelectAllContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 44
                self.match(SimpleSQLParser.STAR)
                pass
            elif token in [SimpleSQLParser.IDENTIFIER]:
                localctx = SimpleSQLParser.SelectColumnsContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 45
                self.columnName()
                self.state = 50
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==SimpleSQLParser.COMMA:
                    self.state = 46
                    self.match(SimpleSQLParser.COMMA)
                    self.state = 47
                    self.columnName()
                    self.state = 52
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ColumnNameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self, i:int=None):
            if i is None:
                return self.getTokens(SimpleSQLParser.IDENTIFIER)
            else:
                return self.getToken(SimpleSQLParser.IDENTIFIER, i)

        def DOT(self):
            return self.getToken(SimpleSQLParser.DOT, 0)

        def getRuleIndex(self):
            return SimpleSQLParser.RULE_columnName

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterColumnName" ):
                listener.enterColumnName(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitColumnName" ):
                listener.exitColumnName(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitColumnName" ):
                return visitor.visitColumnName(self)
            else:
                return visitor.visitChildren(self)




    def columnName(self):

        localctx = SimpleSQLParser.ColumnNameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_columnName)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 57
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
            if la_ == 1:
                self.state = 55
                self.match(SimpleSQLParser.IDENTIFIER)
                self.state = 56
                self.match(SimpleSQLParser.DOT)


            self.state = 59
            self.match(SimpleSQLParser.IDENTIFIER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TableNameContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(SimpleSQLParser.IDENTIFIER, 0)

        def getRuleIndex(self):
            return SimpleSQLParser.RULE_tableName

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTableName" ):
                listener.enterTableName(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTableName" ):
                listener.exitTableName(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTableName" ):
                return visitor.visitTableName(self)
            else:
                return visitor.visitChildren(self)




    def tableName(self):

        localctx = SimpleSQLParser.TableNameContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_tableName)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 61
            self.match(SimpleSQLParser.IDENTIFIER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class JoinClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def JOIN(self):
            return self.getToken(SimpleSQLParser.JOIN, 0)

        def tableName(self):
            return self.getTypedRuleContext(SimpleSQLParser.TableNameContext,0)


        def ON(self):
            return self.getToken(SimpleSQLParser.ON, 0)

        def condition(self):
            return self.getTypedRuleContext(SimpleSQLParser.ConditionContext,0)


        def getRuleIndex(self):
            return SimpleSQLParser.RULE_joinClause

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterJoinClause" ):
                listener.enterJoinClause(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitJoinClause" ):
                listener.exitJoinClause(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitJoinClause" ):
                return visitor.visitJoinClause(self)
            else:
                return visitor.visitChildren(self)




    def joinClause(self):

        localctx = SimpleSQLParser.JoinClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_joinClause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 63
            self.match(SimpleSQLParser.JOIN)
            self.state = 64
            self.tableName()
            self.state = 65
            self.match(SimpleSQLParser.ON)
            self.state = 66
            self.condition()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhereClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def WHERE(self):
            return self.getToken(SimpleSQLParser.WHERE, 0)

        def condition(self):
            return self.getTypedRuleContext(SimpleSQLParser.ConditionContext,0)


        def getRuleIndex(self):
            return SimpleSQLParser.RULE_whereClause

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhereClause" ):
                listener.enterWhereClause(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhereClause" ):
                listener.exitWhereClause(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhereClause" ):
                return visitor.visitWhereClause(self)
            else:
                return visitor.visitChildren(self)




    def whereClause(self):

        localctx = SimpleSQLParser.WhereClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_whereClause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 68
            self.match(SimpleSQLParser.WHERE)
            self.state = 69
            self.condition()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return SimpleSQLParser.RULE_condition

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class SimpleConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a SimpleSQLParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def columnName(self):
            return self.getTypedRuleContext(SimpleSQLParser.ColumnNameContext,0)

        def operator(self):
            return self.getTypedRuleContext(SimpleSQLParser.OperatorContext,0)

        def value(self):
            return self.getTypedRuleContext(SimpleSQLParser.ValueContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSimpleCondition" ):
                listener.enterSimpleCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSimpleCondition" ):
                listener.exitSimpleCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSimpleCondition" ):
                return visitor.visitSimpleCondition(self)
            else:
                return visitor.visitChildren(self)


    class JoinConditionContext(ConditionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a SimpleSQLParser.ConditionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def columnName(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SimpleSQLParser.ColumnNameContext)
            else:
                return self.getTypedRuleContext(SimpleSQLParser.ColumnNameContext,i)

        def EQUALS(self):
            return self.getToken(SimpleSQLParser.EQUALS, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterJoinCondition" ):
                listener.enterJoinCondition(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitJoinCondition" ):
                listener.exitJoinCondition(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitJoinCondition" ):
                return visitor.visitJoinCondition(self)
            else:
                return visitor.visitChildren(self)



    def condition(self):

        localctx = SimpleSQLParser.ConditionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_condition)
        try:
            self.state = 79
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                localctx = SimpleSQLParser.SimpleConditionContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 71
                self.columnName()
                self.state = 72
                self.operator()
                self.state = 73
                self.value()
                pass

            elif la_ == 2:
                localctx = SimpleSQLParser.JoinConditionContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 75
                self.columnName()
                self.state = 76
                self.match(SimpleSQLParser.EQUALS)
                self.state = 77
                self.columnName()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OperatorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EQUALS(self):
            return self.getToken(SimpleSQLParser.EQUALS, 0)

        def GT(self):
            return self.getToken(SimpleSQLParser.GT, 0)

        def LT(self):
            return self.getToken(SimpleSQLParser.LT, 0)

        def GTE(self):
            return self.getToken(SimpleSQLParser.GTE, 0)

        def LTE(self):
            return self.getToken(SimpleSQLParser.LTE, 0)

        def NOT_EQUALS(self):
            return self.getToken(SimpleSQLParser.NOT_EQUALS, 0)

        def getRuleIndex(self):
            return SimpleSQLParser.RULE_operator

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOperator" ):
                listener.enterOperator(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOperator" ):
                listener.exitOperator(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperator" ):
                return visitor.visitOperator(self)
            else:
                return visitor.visitChildren(self)




    def operator(self):

        localctx = SimpleSQLParser.OperatorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_operator)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 81
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & ((1 << SimpleSQLParser.EQUALS) | (1 << SimpleSQLParser.GT) | (1 << SimpleSQLParser.LT) | (1 << SimpleSQLParser.GTE) | (1 << SimpleSQLParser.LTE) | (1 << SimpleSQLParser.NOT_EQUALS))) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMBER(self):
            return self.getToken(SimpleSQLParser.NUMBER, 0)

        def STRING(self):
            return self.getToken(SimpleSQLParser.STRING, 0)

        def getRuleIndex(self):
            return SimpleSQLParser.RULE_value

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValue" ):
                listener.enterValue(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValue" ):
                listener.exitValue(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValue" ):
                return visitor.visitValue(self)
            else:
                return visitor.visitChildren(self)




    def value(self):

        localctx = SimpleSQLParser.ValueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_value)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 83
            _la = self._input.LA(1)
            if not(_la==SimpleSQLParser.NUMBER or _la==SimpleSQLParser.STRING):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LimitClauseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LIMIT(self):
            return self.getToken(SimpleSQLParser.LIMIT, 0)

        def NUMBER(self):
            return self.getToken(SimpleSQLParser.NUMBER, 0)

        def getRuleIndex(self):
            return SimpleSQLParser.RULE_limitClause

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLimitClause" ):
                listener.enterLimitClause(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLimitClause" ):
                listener.exitLimitClause(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLimitClause" ):
                return visitor.visitLimitClause(self)
            else:
                return visitor.visitChildren(self)




    def limitClause(self):

        localctx = SimpleSQLParser.LimitClauseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_limitClause)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 85
            self.match(SimpleSQLParser.LIMIT)
            self.state = 86
            self.match(SimpleSQLParser.NUMBER)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





