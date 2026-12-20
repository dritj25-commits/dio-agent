# GuardAI — Assistente de Segurança Cibernética

## Sobre o projeto

O GuardAI é um assistente de Inteligência Artificial desenvolvido para apoiar estudantes e profissionais no aprendizado e na análise de segurança cibernética.

Seu objetivo é orientar a identificação, compreensão, avaliação e mitigação de vulnerabilidades em ambientes de laboratório e sistemas com autorização explícita.

## Objetivos

- Apoiar o aprendizado em segurança cibernética.
- Orientar análises de vulnerabilidades.
- Explicar riscos e possíveis impactos.
- Recomendar medidas de correção e prevenção.
- Organizar evidências e documentação técnica.

## Funcionalidades

### Análise de vulnerabilidades

A skill `vulnerability-analysis` orienta o processo de análise por meio das seguintes etapas:

1. Definição do escopo e do ambiente autorizado.
2. Coleta e interpretação de evidências.
3. Identificação e classificação de possíveis vulnerabilidades.
4. Avaliação de riscos e impactos.
5. Recomendação de medidas de mitigação.
6. Validação e documentação dos resultados.

## Estrutura do projeto

```text
Projeto_GuardAI/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
└── skills/
    └── vulnerability-analysis/
        └── SKILL.md

## Laboratório prático — SQL Injection

### 1. Objetivo

Demonstrar a identificação, exploração controlada, correção e validação de uma vulnerabilidade de SQL Injection em uma aplicação Python com SQLite.

Todos os testes foram realizados em ambiente local e autorizado.

### 2. Vulnerabilidade identificada

Na versão vulnerável da aplicação, a consulta SQL utilizava interpolação direta da entrada fornecida pelo usuário:

```python
consulta = f"SELECT * FROM usuarios WHERE nome = '{nome}'"
```

Essa implementação permitia que uma entrada maliciosa alterasse a estrutura da consulta SQL.

### 3. Teste da vulnerabilidade

Foi utilizada a seguinte entrada de teste:

```text
' OR '1'='1
```

Comando utilizado:

```bash
curl "http://127.0.0.1:8000/?nome=%27%20OR%20%271%27=%271"
```

Na versão vulnerável, a consulta retornou todos os registros da tabela, demonstrando a falha.

### 4. Medida corretiva

A consulta foi alterada para utilizar parâmetros SQL:

```python
consulta = "SELECT * FROM usuarios WHERE nome = ?"
resultado = conn.execute(consulta, (nome,)).fetchall()
```

A parametrização impede que a entrada do usuário seja interpretada como parte do comando SQL.

### 5. Validação após a correção

Foram realizados dois testes:

**Teste 1 — Entrada maliciosa**

Resultado esperado:

```text
Resultados: []
```

**Teste 2 — Consulta legítima**

Comando:

```bash
curl "http://127.0.0.1:8000/?nome=Adrianne"
```

Resultado:

```text
Resultados: [(1, 'Adrianne')]
```

### 6. Conclusão

A aplicação foi corrigida por meio de consultas parametrizadas. Os testes demonstraram que a entrada maliciosa deixou de retornar todos os registros e que as consultas legítimas continuaram funcionando.

O laboratório demonstra as etapas de identificação, análise, mitigação e validação de uma vulnerabilidade de SQL Injection com apoio do GuardAI.

### 7. Como executar o laboratório

A partir da pasta do projeto:

```bash
cd laboratorio
python3 -m py_compile app.py
python3 app.py
```

Em outro terminal, executar os comandos de teste apresentados nesta documentação.
