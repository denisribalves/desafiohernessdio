# Conectar a busca do You.com (MCP)

A skill `web-search` usa a busca na web do seu harness. Se o harness já pesquisa na web, este guia não é necessário.

O You.com oferece um endpoint MCP para conectar a busca:

```
https://api.you.com/mcp?profile=free
```

O procedimento exato depende do harness. Registre o endpoint como servidor MCP HTTP conforme a documentação oficial da ferramenta utilizada.

Para Claude Code, a documentação oficial pode ser consultada em https://code.claude.com/docs.

Depois de conectar, verifique se a ferramenta de busca aparece no harness e teste uma pergunta sobre informação atual, conferindo se as fontes são citadas.

Segurança: se utilizar uma chave de API, mantenha-a em variável de ambiente ou gerenciador de segredos. Nunca a versione em arquivos ou commits.
