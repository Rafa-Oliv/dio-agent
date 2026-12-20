# Fundamentos de segurança da informação

Conceitos que o agente usa ao analisar vulnerabilidades.

## Vocabulário

- **Vulnerabilidade:** uma fraqueza em um sistema, código ou configuração que pode ser explorada. Exemplo: um login que monta o SQL juntando o texto digitado.
- **Ameaça:** algo ou alguém que pode explorar a vulnerabilidade (um atacante, um malware, até um erro humano).
- **Exploit:** a técnica ou o código que aproveita a vulnerabilidade.
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade e o dano que isso causa. Risco = probabilidade x impacto.
- **Controle (mitigação):** o que reduz o risco, como a consulta parametrizada, o MFA ou o firewall.

Uma vulnerabilidade sozinha não é risco: depende de haver ameaça, de ela ser alcançável e de haver algo valioso a perder.

## A tríade CIA

- **Confidencialidade:** só quem deve ver, vê. (Vazamento de dados quebra a confidencialidade.)
- **Integridade:** os dados não são alterados de forma indevida. (Um atacante mudando registros no banco quebra a integridade.)
- **Disponibilidade:** o sistema funciona quando é preciso. (Um ataque que derruba o serviço quebra a disponibilidade.)

Ao avaliar o impacto, pergunte qual dos três pilares é afetado.

## Severidade

Combine **impacto** e **probabilidade** (tabela em `skills/vulnerability-analysis/SKILL.md`). O mesmo bug pode ser Crítico num servidor exposto na internet e Baixo num laboratório isolado.

## Vulnerabilidades comuns (exemplos)

- **SQL Injection (OWASP A03):** entrada do usuário vira parte do comando SQL. Correção: consultas parametrizadas.
- **Credenciais fracas e força bruta:** senhas curtas ou padrão. Correção: senhas fortes, MFA, bloqueio por tentativas.
- **Configuração insegura:** serviços desnecessários abertos, portas expostas, usuário root com login remoto. Correção: hardening e firewall.
- **Falta de atualização:** software com falhas conhecidas. Correção: aplicar patches.

## Boas práticas

- **Menor privilégio:** dar a cada conta só o acesso necessário.
- **Defesa em camadas:** nenhuma proteção única basta.
- **Validar entrada e tratar saída.**
- **Nunca guardar segredos no código** (senhas, chaves). Use variáveis de ambiente.
- **Registrar e monitorar** (logs) para detectar tentativas de ataque.
- **Atualizar** sistema e dependências.

## Referências

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- MITRE ATT&CK: https://attack.mitre.org
- Para versões e notícias atuais, use a skill `web-search`.
