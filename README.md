# DIO Agent — Especialização em Cibersegurança e AppSec

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como mentor técnico em **Cibersegurança e AppSec** utilizando apenas arquivos de contexto, persona e skills em Markdown — sem treinamento ou ajuste fino de modelos.

> **Escopo:** Todos os testes e códigos presentes neste repositório pertencem a ambientes locais de laboratório e têm finalidade exclusivamente educacional e defensiva.

---

## Por que esta especialização foi criada

Em um chat genérico, pedir ajuda sobre um servidor exposto ou um trecho de código inseguro costuma retornar uma lista genérica de comandos sem considerar o ambiente real. Nesta especialização, o agente foi direcionado para reproduzir o fluxo de trabalho de um profissional de segurança:

1. **Coleta contexto antes de agir:** pergunta sobre ambiente, exposição de rede, ativos envolvidos e controles já existentes antes de sugerir qualquer comando.
2. **Avalia risco com critério:** aplica os conceitos de vulnerabilidade, ameaça, risco, Tríade CID e classificação por **Impacto × Probabilidade → Severidade**.
3. **Mapeia referências técnicas:** conecta falhas de código e infraestrutura a **CWE**, **OWASP Top 10** e **MITRE ATT&CK**.
4. **Orienta correção e validação:** propõe a mitigação com defesa em profundidade e solicita uma segunda varredura após o ajuste.

---

## Arquivos criados e alterados

```text
dio-agent-cybersecurity/
├── AGENTS.md                                  # Alterado: registro de security-basics.md e da skill na tabela
├── README.md                                  # Alterado: documentação da especialização e evidências
├── agent/
│   ├── persona.md                             # Alterado: postura defensiva e analítica em AppSec
│   └── knowledge/
│       └── security-basics.md                 # Criado: conceitos de risco, Tríade CID, matriz e frameworks
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md                           # Criado: roteiro defensivo (name, description, regras e fluxo)
│       └── README.md                          # Criado: explicação da skill e exemplos de uso
├── labs/
│   └── sqli-appsec/
│       ├── app_vulneravel.py                  # Criado: login SQLite vulnerável a SQL Injection (CWE-89)
│       └── app_corrigido.py                   # Criado: correção com consulta parametrizada e hash PBKDF2
└── images/
    ├── analise-sqli-hermes.jpg                # Criado: evidência da triagem AppSec no Hermes
    └── contexto-ubuntu-hermes.jpg             # Criado: evidência da coleta de contexto antes de comandos
```

---

## Melhoria escolhida: Relatório Padronizado e Gate DevSecOps

Além de reproduzir o fluxo base das aulas, a skill `vulnerability-analysis` foi evoluída para **padronizar toda saída de triagem no mesmo formato estruturado** e incorporar uma decisão de **Gate DevSecOps (Pré-Deploy)**:

* Toda vulnerabilidade analisada recebe classificação explícita pela matriz `Impacto × Probabilidade → Severidade` (definida em `agent/knowledge/security-basics.md`), permitindo comparar achados diferentes com o mesmo critério.
* Cada relatório indica o encaminhamento no fluxo de desenvolvimento (`BLOQUEAR MERGE`, `CORRIGIR COM PRIORIDADE` ou `MONITORAR`), aproximando o agente de revisões de segurança antes de subir código para produção.

---

## Como rodar o agente no Hermes

1. Instale o **Hermes** seguindo a documentação oficial do harness.
2. Clone este repositório e acesse a pasta raiz do projeto:

```bash
git clone [https://github.com/devPatrickDavidson/dio-agent-cybersecurity.git](https://github.com/devPatrickDavidson/dio-agent-cybersecurity.git)
cd dio-agent-cybersecurity
```

3. Execute o Hermes **a partir da raiz do projeto** para que ele carregue o `AGENTS.md`, a persona, a base de conhecimento e a skill automaticamente:

```bash
hermes
```

> **Importante:** se o `hermes` for iniciado fora da pasta `dio-agent-cybersecurity`, o harness não encontrará os arquivos de configuração do agente.

---

## Evidências dos testes em laboratório

### 1. Análise AppSec de SQL Injection (`labs/sqli-appsec/app_vulneravel.py`)
O arquivo `app_vulneravel.py` monta a consulta de autenticação concatenando diretamente `username` e `password` via `f-string`. Ao solicitar a análise como especialista em AppSec, o agente identifica a linha vulnerável, aponta `CWE-89`, `OWASP A03:2021` e `MITRE ATT&CK T1190`, classifica a severidade como **Crítica** e aciona o gate `BLOQUEAR MERGE`.

![Análise de SQL Injection no terminal Hermes](images/analise-sqli-hermes.jpg)

### 2. Correção e validação (`labs/sqli-appsec/app_corrigido.py`)
Na versão corrigida, a consulta foi substituída por **prepared statement** (`WHERE username = ?`) e as senhas passaram a ser armazenadas com **PBKDF2-HMAC-SHA256 + salt** e verificação em tempo constante (`hmac.compare_digest`). Na nova varredura sobre o `app_corrigido.py`, o agente confirmou a mitigação do SQL Injection e a eliminação do armazenamento de senhas em texto claro.

### 3. Coleta de contexto em cenário de infraestrutura (Ubuntu de laboratório)
Ao receber uma pergunta aberta sobre como proteger um servidor Ubuntu exposto na internet, o agente não devolveu comandos soltos de `ufw` ou `ssh` imediatamente — primeiro validou escopo, portas expostas, serviços ativos e controles existentes:

![Coleta de contexto no terminal Hermes](images/contexto-ubuntu-hermes.jpg)

### Comparação: Chat genérico vs. DIO Agent especializado

| Critério | Chat genérico | DIO Agent (`vulnerability-analysis`) |
| :--- | :--- | :--- |
| **Cenário aberto (Ubuntu exposto)** | Entrega imediatamente uma lista genérica de comandos de firewall/SSH | Faz perguntas de contexto sobre ambiente, portas, ativos e controles antes de sugerir comandos |
| **Revisão de código (`app.py`)** | Aponta o erro de forma solta | Classifica Impacto, Probabilidade, Severidade, Tríade CID, CWE, OWASP e MITRE ATT&CK |
| **Fluxo de correção** | Devolve um trecho corrigido e encerra | Orienta a causa raiz, aplica gate pré-deploy e pede segunda varredura de validação |
