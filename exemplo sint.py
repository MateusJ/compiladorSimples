# ATIVIDADE PRÁTICA - reconhecedor de estruturas em C

from ply import *
import logging

# Tabela de simbolos
# {ID {valor, tipo, contexto}}
simbolos = {}

# Palavras reservadas <palavra>:<TOKEN>
reserved = {
    'if' : 'IF',
    'else' : 'ELSE',
    'int' : 'INT',
    'float' : 'FLOAT',
    'main': 'MAIN',
    'char': 'CHAR'
}

# Demais TOKENS
tokens = [
    'EQUALS', 'PLUS', 'MINUS', 'TIMES', 'DIVIDE', 'POWER',
    'LPAREN', 'RPAREN', 'LT', 'LE', 'GT', 'GE', 'NE',
    'COMMA', 'INTEGER', 'FLOATN', 'STRING',
    'ID', 'SEMICOLON', 'RBRACES', 'LBRACES'
] + list(reserved.values())

t_ignore = ' \t\n'

def t_REM(t):
    r'REM .*'
    return t

# Definição de Identificador com expressão regular r'<expressão>'
def t_ID(t):
    r'[a-zA-Z][a-zA-Z0-9]*'
    t.type = reserved.get(t.value,'ID')    # Check for reserved words
    return t

t_EQUALS = r'='
t_PLUS = r'\+'
t_MINUS = r'-'
t_TIMES = r'\*'
t_POWER = r'\^'
t_DIVIDE = r'/'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_LBRACES = r'\{'
t_RBRACES = r'\}'
t_SEMICOLON = r'\;'
t_LE = r'<='
t_GE = r'>='
t_NE = r'!='
t_LT = r'<'
t_GT = r'>'
t_COMMA = r'\,'
t_INTEGER = r'\d+'
t_FLOATN = r'((\d*\.\d+)(E[\+-]?\d+)?|([1-9]\d*E[\+-]?\d+))'
t_STRING = r'\".*?\"'

def t_error(t):
    print("Illegal character %s" % t.value[0])
    t.lexer.skip(1)

# Constroi o analisador léxico
lexer = lex.lex()

# Define-se os procedimentos associados as regras de
# produção da gramática (também é quando definimos a gramática)

#def p_<nome>(p):
#    '<não_terminal> : <TERMINAIS> <nao_terminais> ... ' 
#    <ações semânticas>
# -> ''' para regras com |

def p_inicial(p):
    'inicial : INT MAIN LPAREN RPAREN bloco SEMICOLON'
    print("Reconheci INICIAL")

def p_bloco(p):
    '''bloco : LBRACES declaracoes comandos RBRACES'''
    print("Reconheci Bloco")

def p_declaracoes(p):
    '''declaracoes : tipos ID SEMICOLON declaracoes
                | tipos ID EQUALS expressoes SEMICOLON declaracoes
                | vazio'''
    print("Reconheci Declarações")

def p_tipos(p):
    ''' tipos : INT 
            | CHAR 
            | FLOAT'''
    p[0] = p[1]

def p_expressoes(p):
    '''expressoes : expressoes PLUS expressoes
                | expressoes MINUS expressoes
                | expressoes TIMES expressoes
                | expressoes DIVIDE expressoes
                | LPAREN expressoes RPAREN
                | INTEGER
                | FLOATN
                | ID'''
    print("Reconheci Expressão")

def p_comandos(p):
    '''comandos : condicional comandos
                | conta comandos
                | vazio'''
    print("Reconheci Comando")

def p_condicional(p):
    '''condicional : IF LPAREN expCondicional RPAREN bloco ELSE bloco
                | IF LPAREN expCondicional RPAREN bloco ELSE condicional
                | IF LPAREN expCondicional RPAREN bloco'''
    print("Reconheci Condicional")

def p_expCondicional(p):
    '''expCondicional : expressoes LT expressoes
                | expressoes LE expressoes
                | expressoes GT expressoes
                | expressoes GE expressoes
                | expressoes NE expressoes
                | expressoes EQUALS expressoes'''
    print("Reconheci Expressão Condicional")

def p_conta(p):
    '''conta : ID EQUALS expressoes SEMICOLON'''
    print("Reconheci Conta")

def p_vazio(p):
    '''vazio : '''

yacc.yacc()

logging.basicConfig(
    level=logging.INFO,
    filename="parselog.txt"
)

# entrada do arquivo
file = open("input.txt",'r')
data = file.read()

# string de teste como entrada do analisador léxico
lexer.input(data)

# Tokenização
for tok in lexer:
     print(tok)

# chama o parser
yacc.parse(data, debug=logging.getLogger())
