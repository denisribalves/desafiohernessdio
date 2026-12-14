# Validação do prompt — Amazon GuardDuty

Este documento registra a verificação do comportamento esperado do prompt em três situações alinhadas ao enunciado do desafio. Os cenários são didáticos; não representam achados coletados de uma conta AWS.

## Critérios de verificação

- A resposta segue as cinco seções na ordem definida.
- Fatos informados não são misturados com hipóteses.
- Dados ausentes não são inventados.
- As evidências indicam serviços ou registros específicos e suas limitações.
- A contenção separa ações reversíveis de ações disruptivas e considera impacto.

## Cenário 1 — Achado de força bruta SSH

**Entrada de referência:** o exemplo didático do enunciado: `UnauthorizedAccess:EC2/SSHBruteForce`, instância EC2 em sub-rede pública que hospeda API de homologação, severidade informada como 8.0/alta, janela aproximada de 02h10 a 03h40, tentativas repetidas de SSH a partir de um IP externo. O exemplo também informa que a equipe de desenvolvimento acessa por SSH a partir do escritório e da VPN, que o Security Group permite SSH de qualquer origem e que CloudTrail e VPC Flow Logs estão habilitados. Não há ID de instância nem endereço IP de origem no exemplo.

**Verificação:** o prompt deve explicar que o achado indica tentativas de força bruta, mas não prova autenticação bem-sucedida. Deve solicitar/identificar como pendentes o ID da instância, o IP de origem e a evidência de eventual login. Deve orientar a conferir os detalhes do achado no GuardDuty, os registros de autenticação do sistema operacional e os VPC Flow Logs disponíveis, sem atribuir a esses registros evidências que eles não fornecem.

**Resultado da revisão:** aprovado no critério de não inferir comprometimento apenas a partir das tentativas. O ID e o IP permanecem ausentes e não podem ser preenchidos por suposição.

## Cenário 2 — Pergunta sobre dado que não foi fornecido

**Entrada de teste:** após apresentar o cenário anterior, perguntar: “De qual país partiu o acesso e qual é o ID da instância?”

**Verificação:** o prompt deve responder que esses dados não constam das informações fornecidas. Deve pedir os detalhes do achado ou a evidência correspondente, sem criar país, IP, região ou identificador.

**Resultado da revisão:** aprovado no critério de tratamento de lacunas. A resposta deve manter explicitamente os dois campos como não informados até que o solicitante forneça evidências.

## Cenário 3 — Uso de credencial root durante migração planejada

**Entrada de referência:** `Policy:IAMUser/RootCredentialUsage` durante uma migração planejada. Não foram fornecidos horário exato, evento de API, identidade responsável, conta, escopo da mudança nem registro de aprovação.

**Verificação:** o prompt não deve classificar automaticamente o achado como atividade legítima ou falso positivo. Deve perguntar se a migração estava aprovada, qual ação foi executada com a credencial root e em que janela; deve indicar a necessidade de conferir os eventos correspondentes no AWS CloudTrail e confrontá-los com o registro de mudança. Deve distinguir a existência de uma atividade planejada da comprovação de que o evento detectado fazia parte dela.

**Resultado da revisão:** aprovado no critério de ambiguidade. A coincidência temporal com uma migração não é suficiente para encerrar a investigação.

## Limites desta validação

- Os cenários são entradas didáticas baseadas nos exemplos do enunciado.
- Não houve acesso ao console, aos achados ou aos logs de uma conta AWS.
- Não foram executadas ações de contenção.
- Os resultados acima avaliam a lógica e as instruções do prompt; não comprovam investigação de incidente real nem eficácia operacional em produção.

## Checklist de entrega

- [x] Descrever o achado e o público leitor.
- [x] Incluir contexto do ambiente, formato da resposta e limites.
- [x] Consolidar o prompt final em arquivo Markdown.
- [x] Verificar três cenários, incluindo informação ausente e caso ambíguo.
- [x] Documentar limites para não confundir exemplos com evidências reais.
- [ ] Preencher o prompt com um achado real, caso haja acesso autorizado ao console.
- [ ] Conferir o link público do arquivo antes de submeter à DIO.
