# 🔄 Conversor de IP (Decimal ↔ Binário)

Um mini projeto em Python que converte:

- IPv4 decimal → binário
- IPv4 binário → decimal


## Como funciona um IP?

Um IPv4 tem 4 partes separadas por ponto:

Exemplo:

192.168.0.1

Cada parte:
- Vai de 0 a 255
- Em binário usa 8 bits

Exemplo convertido:

192 → 11000000  
168 → 10101000  
0 → 00000000  
1 → 00000001  

Resultado final:

11000000.10101000.00000000.00000001


## O que o programa faz?

✔ Converte IP decimal para binário  
✔ Converte IP binário para decimal  
✔ Valida se o IP é válido  
✔ Trata erros para não quebrar o programa  
✔ Menu interativo no terminal  


## 🛠 Tecnologias usadas

- Python 3
- Funções
- Loop `while`
- Condicionais
- Tratamento de erro (`try/except`)
- Conversão de base numérica


## ▶ Como rodar o projeto

1. Clone o repositório:
```
git clone https://github.com/guilherme28-tech/conversor-ip-python.git
```
2. Entre na pasta:
```
cd conversor-ip-python
```
3. Execute o arquivo:

python main.py


## 💡 Exemplo de uso

Entrada:

192.168.0.1

Saída:

11000000.10101000.00000000.00000001


## Objetivo do projeto

Esse projeto foi feito para praticar:

- Manipulação de strings
- Validação de dados
- Estrutura de programas interativos
- Conversão entre decimal e binário
