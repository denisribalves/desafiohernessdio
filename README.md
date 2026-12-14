# DIO Agent — Análise de Vulnerabilidades

Projeto do desafio da DIO para especializar o **DIO Agent** em análise de vulnerabilidades e segurança de aplicações, usando instruções, conhecimento e skills em arquivos — sem treinar ou modificar o modelo de IA.

O projeto parte da estrutura pública do [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent). A estrutura-base e as skills educacionais foram preservadas; as alterações deste desafio adicionam orientação de AppSec e análise de vulnerabilidades.

## Objetivos do desafio

- Identificar e explicar vulnerabilidades com base em evidências e contexto.
- Avaliar impacto, probabilidade e severidade sem inventar CVEs ou pontuações.
- Orientar correções e validações de forma prática.
- Conduzir testes somente em aplicações próprias ou ambientes explicitamente autorizados.
- Ensinar a diferença entre uma implementação vulnerável e uma correção com consultas parametrizadas.

## Estrutura

```text
.
├── app.py
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── docs/
│   ├── glossary.md
│   └── youcom-mcp.md
└── skills/
    ├── README.md
    ├── vulnerability-analysis/
    │   ├── SKILL.md
    │   └── README.md
    └── [skills educacionais originais]
```

## Laboratório local: SQL Injection

O arquivo `app.py` contém uma demonstração didática local com SQLite em memória. O modo vulnerável concatena entradas na consulta SQL; o modo seguro usa parâmetros vinculados.

Requisitos: Python 3.10 ou superior. Não há dependências externas.

### Executar

```bash
python app.py --mode vulnerable --username "' OR '1'='1" --password qualquer
python app.py --mode secure --username "' OR '1'='1" --password qualquer
```

No primeiro comando, a entrada altera a lógica da consulta e pode retornar registros indevidamente. No segundo, a mesma entrada é tratada como dado literal e não como parte do comando SQL.

Para comparar com uma autenticação válida:

```bash
python app.py --mode secure --username alice --password senha123
```

O banco é recriado em memória a cada execução e contém apenas usuários fictícios. O exemplo não inicia servidor, não acessa rede e não deve ser adaptado para testar sistemas de terceiros sem autorização.

## Como usar a skill

Abra o repositório no harness compatível com `AGENTS.md` (por exemplo, Hermes, Claude Code ou Codex). O agente identifica pedidos de análise de vulnerabilidades e consulta `skills/vulnerability-analysis/SKILL.md`.

A skill orienta o agente a:
1. Confirmar escopo, autorização e contexto técnico.
2. Solicitar evidências suficientes antes de concluir.
3. Descrever o achado, ativo afetado e condições de exploração.
4. Avaliar impacto, probabilidade e severidade com justificativa.
5. Recomendar correção priorizada e validação pós-correção.
6. Comunicar limitações e incertezas.

## Testes do laboratório

```bash
python -m py_compile app.py
python app.py --mode vulnerable --username "' OR '1'='1" --password qualquer
python app.py --mode secure --username "' OR '1'='1" --password qualquer
python app.py --mode secure --username alice --password senha123
```

Resultado esperado: a entrada de SQL Injection retorna os registros no modo vulnerável e não autentica no modo seguro; as credenciais fictícias válidas autenticam no modo seguro.

## Limites

- Laboratório didático e isolado; não é uma ferramenta de exploração.
- Não execute testes contra ativos sem autorização explícita.
- Não exponha credenciais, dados pessoais, tokens ou informações de produção.
- Não atribua CVE/CVSS ou severidade sem evidências e metodologia identificadas.
- A classificação depende do contexto, exposição, controles existentes e impacto no negócio.

## Créditos e licença

Estrutura-base do agente: [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One. Este repositório mantém a licença MIT presente no projeto e identifica as alterações específicas deste desafio.
