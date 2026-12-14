# Fundamentos de segurança e análise de vulnerabilidades

Este documento fornece conceitos de referência para orientar análises didáticas. A avaliação de um caso real depende de evidências, arquitetura, exposição e contexto do negócio.

## Vulnerabilidade, ameaça, risco e impacto

- **Vulnerabilidade:** fraqueza em software, configuração, processo ou controle que pode ser explorada.
- **Ameaça:** circunstância ou agente capaz de explorar uma fraqueza.
- **Risco:** combinação contextual de probabilidade e consequência.
- **Impacto:** efeito técnico ou de negócio caso o cenário se concretize.
- **Mitigação:** medida que reduz probabilidade, impacto ou exposição.
- **Correção:** alteração que elimina ou reduz a causa da vulnerabilidade.

Não confunda a existência de uma fraqueza com exploração confirmada.

## SQL Injection (SQLi)

SQL Injection ocorre quando dados controlados pelo usuário são incorporados indevidamente à estrutura de uma consulta SQL. A entrada passa a influenciar a lógica do comando em vez de ser tratada apenas como dado.

### Causa comum

Construção de consultas por concatenação ou interpolação de strings com entradas não confiáveis.

### Prevenção

1. Use consultas parametrizadas (prepared statements) e parâmetros vinculados.
2. Evite construir SQL concatenando dados fornecidos pelo usuário.
3. Aplique privilégio mínimo à conta de banco de dados.
4. Valide dados conforme a regra de negócio; validação não substitui parametrização.
5. Evite retornar mensagens de erro internas ao usuário.
6. Registre eventos relevantes sem armazenar senhas ou dados sensíveis.
7. Teste a correção em ambiente autorizado e controlado.

### Exemplo conceitual em Python/SQLite

Vulnerável:

```python
query = "SELECT * FROM users WHERE username = '" + username + "'"
cursor.execute(query)
```

Parametrizado:

```python
query = "SELECT * FROM users WHERE username = ?"
cursor.execute(query, (username,))
```

O marcador `?` representa um parâmetro. O valor é enviado separadamente e não altera a estrutura SQL.

## Avaliação e priorização

Considere, no mínimo:

- **Ativo:** aplicação, endpoint, banco, conta ou componente afetado.
- **Exposição:** internet, rede interna, acesso autenticado, ambiente local.
- **Pré-condições:** autenticação, privilégios, interação do usuário e acesso necessário.
- **Impacto:** confidencialidade, integridade, disponibilidade e consequências operacionais.
- **Controles:** WAF, segmentação, monitoramento, privilégio mínimo e outras barreiras.
- **Evidência:** logs, código, configuração, teste reproduzível e versão afetada.

Se usar uma matriz de risco, documente os critérios e a escala adotada. Não invente probabilidade, CVE ou CVSS. Se os dados forem insuficientes, classifique como avaliação preliminar e diga o que falta.

## Estrutura mínima de um achado

1. Título objetivo.
2. Ativo e ambiente afetados.
3. Resumo e evidências observadas.
4. Condições necessárias para exploração.
5. Impacto técnico e de negócio.
6. Probabilidade e severidade, com critérios e ressalvas.
7. Recomendação de correção.
8. Plano de validação após a correção.
9. Limitações e informações pendentes.

## Validação

A validação deve confirmar que:
- a causa foi removida, não apenas ocultada;
- entradas são tratadas como dados;
- comportamento legítimo continua funcionando;
- testes negativos e positivos foram executados;
- logs e controles não expõem dados sensíveis;
- a alteração não introduziu regressões.

## Referências oficiais

- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- OWASP Web Security Testing Guide: https://owasp.org/www-project-web-security-testing-guide/
- CWE-89 — Improper Neutralization of Special Elements used in an SQL Command: https://cwe.mitre.org/data/definitions/89.html
- NIST SP 800-30 — Guide for Conducting Risk Assessments: https://csrc.nist.gov/pubs/sp/800/30/r1/final
