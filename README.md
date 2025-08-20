# Calculadora ANTLR4 em Python

Este projeto é uma calculadora que utiliza ANTLR4 para gerar o analisador léxico e sintático em Python. Feito para o trabalho da matéria de Compiladores e Interpretadores.

## Pré-requisitos
- Python 3 instalado
- ANTLR4 instalado (Java)
- Pacote antlr4-python3-runtime instalado

## Instalação do ANTLR4
1. Baixe o jar do ANTLR4 em: https://www.antlr.org/download/antlr-4.13.1-complete.jar
2. Coloque o arquivo `antlr-4.13.1-complete.jar` em uma pasta conhecida.
3. Adicione o seguinte alias ao seu `.zshrc` ou `.bashrc`:
   ```sh
   alias antlr4='java -jar /caminho/para/antlr-4.13.1-complete.jar'
   ```

## Gerando os arquivos Python a partir da gramática
Dentro da pasta `calculator/`, execute:
```sh
antlr4 -Dlanguage=Python3 -visitor Calc.g4
```
Isso irá gerar os arquivos `CalcLexer.py`, `CalcParser.py`, `CalcVisitor.py` e outros necessários.

## Instalando dependências Python
No terminal, execute:
```sh
pip install antlr4-python3-runtime
```

## Executando o projeto
Na pasta `calculator/`, rode:
```sh
python3 main.py
```

Você verá o prompt da calculadora. Digite expressões matemáticas e pressione Enter para ver o resultado.

## Exemplo de uso
```
>>> 1+2*3
7.0
>>> (4+5)/2
4.5
```

## Observações
- Se modificar a gramática `Calc.g4`, gere novamente os arquivos Python.
- O projeto está preparado para operações básicas e variáveis, conforme implementado em `EvalVisitor`.

## Estrutura do projeto
```
calculator/
  Calc.g4
  CalcLexer.py
  CalcParser.py
  CalcVisitor.py
  main.py
```
