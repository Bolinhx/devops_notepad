# Bloco de Anotações DevOps: Uma Jornada Prática

Bem-vindo!!

Este repositório é um diário de bordo público da minha jornada de estudos práticos no universo DevOps. O objetivo é documentar cada passo, desde os conceitos fundamentais até a implementação de um ciclo de vida de software completo e automatizado.

Este projeto nasceu como uma forma de aplicar e modernizar os conceitos apresentados em nossa base literária, adaptando as ferramentas e práticas para o cenário tecnológico atual.

## Nosso Guia: A Base Literária
<img width="700" height="1000" alt="capa do livro DevOps na prática: Entrega de software confiável e automatizada"" src="https://github.com/user-attachments/assets/a94cdc81-4d18-48f3-bd58-05e2229b9f7f" />


Começamos esta jornada usando como guia e inspiração o livro **"DevOps na prática: Entrega de software confiável e automatizada"**, de Danilo Sato.

O livro fornece uma base conceitual fantástica. No entanto, como o mundo da tecnologia evolui rapidamente, um dos nossos objetivos aqui é pegar os cenários propostos no livro e implementá-los com ferramentas mais modernas que se tornaram padrão na indústria (ex: trocar Puppet por Ansible, Nagios por Prometheus, e explorar a fundo o ecossistema de contêineres com Docker e Kubernetes).

## Objetivo Deste Repositório

* **Aprender na Prática:** Ir além da teoria, implementando cada ferramenta em um contexto real.
* **Documentar o Processo:** Criar um registro de cada "aula", incluindo os desafios, os erros e as soluções encontradas.
* **Construir um Portfólio:** Servir como um portfólio de projetos que demonstra conhecimento prático nas principais ferramentas de DevOps.
* **Criar um Material de Consulta:** Funcionar como um "bloco de anotações" pessoal para referência futura.

## Como Este Repositório Está Organizado

Este repositório funciona como um **monorepo de estudos**. Cada diretório na raiz representa um **módulo de aprendizado** ou uma "aula" focada em uma tecnologia ou conceito específico.

Cada módulo é autocontido e possui seu próprio `README.md` com:
* O objetivo específico daquele exercício.
* Os conceitos abordados.
* Instruções detalhadas de como executar o projeto daquele módulo.

## Módulos de Estudo Atuais

Aqui está a lista dos módulos que desenvolvemos até agora.

| Módulo | Descrição | Status |
| :--- | :--- | :--- |
| **[01 - Docker Basics](./docker_basics/)** | Containerização de uma aplicação web multi-serviço (Python/Flask + Redis) usando `Dockerfile` e `Docker Compose`. Aborda redes, volumes para persistência e bind mounts para desenvolvimento ágil. | Concluído ✅ |
| **02 - Automação de Configuração (Ansible)** | *Próximos passos: Usar Ansible para provisionar o software dentro de uma VM.* | A fazer 📝 |
| **03 - Infraestrutura como Código (Terraform)** | *Próximos passos: Provisionar infraestrutura em um provedor de nuvem.* | A fazer 📝 |
| **04 - Orquestração (Kubernetes)** | *Próximos passos: Fazer o deploy da nossa aplicação Docker em um cluster Kubernetes local.* | A fazer 📝 |
| **05 - CI/CD (Jenkins/GitLab)** | *Próximos passos: Criar uma esteira de automação para build, teste e deploy.* | A fazer 📝 |
| **06 - Monitoramento (Prometheus + Grafana)**| *Próximos passos: Implementar o monitoramento do nosso ambiente.* | A fazer 📝 |

---
Este `README` será atualizado conforme novos módulos forem adicionados.
