# Fundamentos de Cibersegurança e AppSec

Base de referência utilizada pelo agente para conduzir triagens, revisões de código e análises de risco de forma estruturada e defensiva.

---

## 1. Conceitos Fundamentais

* **Ativo:** qualquer recurso com valor para a organização ou usuário (dados, credenciais, código-fonte, servidores, sessões ativas).
* **Vulnerabilidade:** fraqueza técnica, falha de design, erro de configuração ou lacuna processual que pode ser explorada (ex.: consulta SQL concatenada, porta administrativa exposta sem restrição).
* **Ameaça:** agente, evento ou circunstância capaz de explorar uma vulnerabilidade e causar dano (ex.: atacante externo, script automatizado de varredura, credencial vazada).
* **Risco:** combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** resultante sobre o ativo (`Risco = Probabilidade × Impacto`).

---

## 2. Tríade CID (CIA Triad)

Toda análise deve explicitar qual(is) pilar(es) o problema compromete:

* **Confidencialidade:** garante que dados e segredos sejam acessados apenas por entidades autorizadas. *(Violada por vazamento de banco, SQL Injection com extração de dados, exposição de credenciais).*
* **Integridade:** assegura que dados, código e configurações não sejam alterados ou corrompidos sem autorização. *(Violada por adulteração de registros, injeção de comandos, bypass de autenticação).*
* **Disponibilidade:** garante que sistemas e serviços permaneçam operacionais para usuários legítimos quando necessários. *(Violada por DoS/DDoS, ransomware, exaustão de recursos).*

---

## 3. Matriz de Severidade (Impacto × Probabilidade)

Para permitir comparação consistente entre achados diferentes, toda análise deve classificar o risco usando a matriz abaixo:

| Probabilidade \ Impacto | Baixo | Médio | Alto | Crítico |
| :--- | :---: | :---: | :---: | :---: |
| **Alta** (exposto à internet / exploit trivial) | Média | Alta | Crítica | Crítica |
| **Média** (exige pré-condição ou acesso autenticado) | Baixa | Média | Alta | Crítica |
| **Baixa** (acesso local restrito / alta complexidade) | Baixa | Baixa | Média | Alta |

---

## 4. Frameworks de Referência

* **OWASP Top 10 / ASVS:** classificação de riscos e requisitos de verificação em aplicações web e APIs (ex.: `A03:2021 - Injection`, `A01:2021 - Broken Access Control`).
* **CWE (Common Weakness Enumeration):** identificador preciso da fraqueza de código ou configuração (ex.: `CWE-89` para SQL Injection, `CWE-798` para credenciais hardcoded).
* **MITRE ATT&CK:** mapeamento de táticas e técnicas adversariais observadas em ataques reais (ex.: `T1190 - Exploit Public-Facing Application`, `T1078 - Valid Accounts`).

---

## 5. Princípios e Boas Práticas Defensivas

* **Defesa em Profundidade:** não depender de um único controle (combinar validação de entrada, consulta parametrizada, menor privilégio no banco, WAF e monitoramento).
* **Princípio do Menor Privilégio:** contas de usuário, serviços e conexões de banco devem possuir apenas as permissões estritamente necessárias para sua função.
* **Nunca Confiar na Entrada do Usuário:** validar tipo, formato e tamanho no lado do servidor e usar consultas parametrizadas (*prepared statements*) ou ORMs seguros.
* **Hardening e Redução de Superfície de Ataque:** fechar portas desnecessárias, desabilitar login root direto via SSH, exigir autenticação por chave, manter pacotes atualizados e isolar serviços internos.
* **Shift-Left / DevSecOps:** revisar alterações de código e infraestrutura **antes** do merge ou deploy em produção, bloqueando padrões inseguros ainda na esteira de desenvolvimento.
