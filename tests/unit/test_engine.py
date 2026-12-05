from mx714.engine.tokenizer import tokenize
from mx714.engine.parser import parse
from mx714.engine.evaluator import evaluate

expr = '1 + 1'
tokens = tokenize(expr)
print('tokens:', tokens)
ast = parse(tokens)
print('ast:', ast)
result = evaluate(ast)
print('result:', result)