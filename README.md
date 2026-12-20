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
