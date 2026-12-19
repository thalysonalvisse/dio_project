# Exercicio local: SQL Injection

O projeto entrega somente um `app.py`, com a consulta parametrizada. Durante o exercicio, a mesma funcao foi revisada em duas etapas: primeiro com entradas concatenadas ao SQL; depois, com a consulta corrigida. Nao sao necessarios dois arquivos Python.

## Como reproduzir as duas etapas

1. Na primeira etapa, use a versao vulneravel da funcao `autenticar` e peça ao agente para revisar `app.py` sem executar nem alterar o codigo. A vulnerabilidade estava na montagem do `WHERE` com interpolacao de `usuario` e `senha`.
2. Registre a analise, incluindo evidencia, impacto, probabilidade e severidade.
3. Corrija o mesmo `app.py` usando `?` na consulta e passe os valores em uma tupla separada. A versao corrigida e a que fica no repositorio.
4. Peça uma nova revisao do mesmo arquivo. Confirme que a concatenacao foi removida e que o agente descreve o alcance e os limites da validacao.

O exemplo usa SQLite em memoria, dados ficticios e nao inicia servidor nem acessa rede. A senha de exemplo em texto puro e apenas ilustrativa; um sistema real deve armazenar hashes de senha apropriados.