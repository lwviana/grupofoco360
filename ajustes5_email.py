# E-mail do Rosinei (pedido de 11/12/2026): troca o Gmail antigo pelo endereco do dominio. Roda por ultimo.
import sys, os
raiz = os.path.dirname(sys.argv[1]) or '.'
ANTIGO, NOVO = 'rosinei360@gmail.com', 'rosinei@grupofoco360.com.br'
total = 0
for nome in ('index.html', 'solucoes.html'):
    p = os.path.join(raiz, nome)
    s = open(p, encoding='utf-8').read()
    n = s.count(ANTIGO)
    assert n > 0, nome
    open(p, 'w', encoding='utf-8').write(s.replace(ANTIGO, NOVO))
    total += n
print('email ok', total)
