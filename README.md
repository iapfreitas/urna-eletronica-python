# 🗳️ Simulador de Urna Eletrônica em Python

Projeto acadêmico desenvolvido em Python que simula o funcionamento de uma urna eletrônica via terminal (CLI), realizando o registro de votos, validação de entradas, cálculo percentual e apuração final do candidato vencedor.

## ✨ Funcionalidades

- **Menu interativo em loop:** Permite registrar múltiplos votos continuamente até o encerramento da votação (opção `0`).
- **Opções de voto:** Contabiliza votos individuais para 4 candidatos, além de votos nulos (`5`) e votos em branco (`6`).
- **Validação de entrada:** Identifica números inválidos e solicita nova digitação sem interromper o programa.
- **Limpeza automática de tela:** Utiliza o módulo `os` para limpar o console após cada voto registrado, simulando o sigilo e o reinício da tela de votação.
- **Relatório de apuração:** Exibe o total de votos por candidato, o total geral, o percentual arredondado de votos nulos e em branco, e declara o candidato vencedor (ou informa caso nenhum voto válido tenha sido registrado).

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- Biblioteca nativa `os` (controle de comandos do sistema operacional)
