# Do Alerta à Resposta — Investigação de achados do Amazon GuardDuty

Projeto do **Desafio Criativo da DIO** que organiza um prompt para orientar uma IA na investigação de achados do Amazon GuardDuty.

## Objetivo

Transformar as informações de um achado em uma investigação estruturada, com hipóteses, evidências a verificar e recomendações de contenção que possam ser justificadas pelo contexto do ambiente.

O trabalho segue as três etapas do enunciado:
1. Descrever o achado, o recurso afetado, a severidade, o período, o público leitor e a decisão esperada.
2. Acrescentar o contexto conhecido do ambiente, a ordem da resposta e limites explícitos contra a invenção de dados.
3. Consolidar o prompt e verificar seu comportamento em cenários distintos, incluindo perguntas sobre informações ausentes e um caso ambíguo.

## Entregáveis

- **[Prompt final de investigação](prompt-investigacao-guardduty.md):** modelo reutilizável para preencher com dados reais do console e do ambiente.
- **[Validação do prompt](validacao-do-prompt.md):** cenários de verificação, comportamento esperado e limites da validação.

## Como utilizar

1. Abra o arquivo `prompt-investigacao-guardduty.md`.
2. Preencha os campos com dados observados no GuardDuty e informações confirmadas pela equipe responsável.
3. Quando um dado não estiver disponível, registre `não informado` ou `não verificado`; não estime nem invente.
4. Cole o prompt preenchido em uma IA de sua preferência.
5. Confira se a resposta mantém a ordem solicitada, diferencia fatos de hipóteses, indica fontes concretas de evidência e separa contenção reversível de ações disruptivas.
6. Atualize o contexto e repita a análise quando novas evidências forem obtidas.

## Princípios adotados

- **Rastreabilidade:** conclusões devem apontar para dados ou evidências.
- **Transparência:** fatos, hipóteses e lacunas são identificados separadamente.
- **Contexto:** a interpretação depende da função do recurso e dos controles realmente existentes.
- **Prudência operacional:** ações com impacto são explicadas antes de serem recomendadas.
- **Sem execução automática:** o prompt apoia a análise; não realiza alterações na conta AWS.

## Limites

Este repositório contém um artefato de engenharia de prompt. Não contém integração com AWS, automação de resposta a incidentes, scripts de coleta, simulador de ataques ou conexão com uma conta. Nenhum achado real foi fornecido para este exercício; os cenários de validação são exemplos didáticos, não evidências de uma conta AWS.

## Descrição curta

Prompt estruturado para investigar achados do Amazon GuardDuty, organizar hipóteses e evidências, evitar conclusões sem fundamento e apoiar decisões de contenção com contexto operacional.

## Origem do desafio

Desafio Criativo da DIO: **Do Alerta à Resposta: Prompt para Investigar um Achado do Amazon GuardDuty**.
