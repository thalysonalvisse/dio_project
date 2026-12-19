# Fundamentos de segurança

## Conceitos básicos

- **Ativo:** dado, serviço, sistema ou recurso que tem valor e precisa de proteção.
- **Vulnerabilidade:** fraqueza que pode ser explorada e causar dano.
- **Ameaça:** circunstância ou agente capaz de explorar uma vulnerabilidade.
- **Risco:** combinação da chance de um evento ocorrer e do impacto que ele causaria. Uma avaliação depende do contexto e das evidências disponíveis.

## Tríade CIA

- **Confidencialidade:** somente pessoas autorizadas acessam a informação.
- **Integridade:** dados e sistemas não são alterados sem autorização.
- **Disponibilidade:** serviços e dados ficam acessíveis quando necessários.

Uma falha pode afetar uma ou mais partes da tríade. Por exemplo, uma consulta SQL vulnerável pode expor dados (confidencialidade) ou permitir alterações indevidas (integridade), dependendo do sistema e das permissões.

## Boas práticas

- Use consultas parametrizadas em vez de montar SQL concatenando entradas da pessoa usuária.
- Valide entradas conforme o formato esperado e aplique privilégio mínimo às contas e serviços.
- Não armazene segredos no código nem compartilhe credenciais em logs ou capturas de tela.
- Faça testes somente em sistemas próprios ou com autorização explícita e escopo definido.
- Corrija a causa da falha e valide a correção com verificações locais, controladas e proporcionais.
- Registre limitações: uma checagem pontual não prova que todo o sistema está seguro.
