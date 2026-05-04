# Processador de Timesheets em Python

O objetivo deste desavio é aplicar um conjunto de regras de negócio para gerar um sumário analítico determinístico, que é salvo no arquivo `result.json` dentro do container.

## Tecnologias Utilizadas

- **Python 3.12:** Utilizado para toda a lógica de processamento de dados, com a restrição de usar apenas bibliotecas nativas do Python.
- **Docker:** A aplicação é encapsulada em uma imagem Docker leve, baseada em `python:3.12-alpine`, garantindo um ambiente de execução isolado e consistente.
- **Docker Compose:** Orquestra a construção da imagem e a execução do container, simplificando todo o processo em um único comando.

## Instruções de Execução

O projeto foi desenhado para ser executado sem a necessidade de qualquer configuração de ambiente local ou instalação de dependências na máquina do avaliador.

### Pré-requisitos

-   Docker
-   Docker Compose

### Passo 1: Executando a Aplicação

Na raiz do projeto, execute o comando abaixo. Ele irá construir a imagem Docker, iniciar o container e executar o script de processamento.

```bash
docker compose up --build
```

O script será executado e, ao finalizar com sucesso, o container irá parar com o código de saída `0`.

### Passo 2: Extraindo o Arquivo de Resultado

O arquivo `result.json` é gerado dentro do sistema de arquivos isolado do container. Para copiá-lo para a sua máquina local (no mesmo diretório do projeto), execute o seguinte comando após a finalização do passo anterior:

```bash
docker cp desafio-dev:/app/result.json .
```

> **Nota:** O comando assume que o nome do serviço no `docker-compose.yml` é `desafio-dev`, que é o nome padrão do container gerado.
