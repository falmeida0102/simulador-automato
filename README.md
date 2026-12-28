# Simulador de autômato finito

Programa em Python que recebe uma palavra e diz se ela é aceita por um **autômato finito determinístico (AFD)**, mostrando cada mudança de estado no caminho. Foi meu trabalho da disciplina de Teoria da Computação, em 2026.

O autômato reconhece variações do meu nome: a palavra começa com `fi`, pode ter qualquer quantidade de `l` e `i` no meio e termina com `pe`. Em expressão regular: `fi(l|i)*pe`.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> q0
    q0 --> q1: f
    q1 --> q2: i
    q2 --> q2: l, i
    q2 --> q3: p
    q3 --> q4: e
    q4 --> [*]
```

Se a letra não tiver transição a partir do estado atual, a palavra é rejeitada na hora.

## Exemplos

| Palavra | Resultado |
| --- | --- |
| `filipe` | Aceita |
| `fipe` | Aceita |
| `fillliipe` | Aceita |
| `filip` | Não aceita (para em q3, que não é final) |
| `felipe` | Não aceita (não há transição de q1 com `e`) |

## Como rodar

Precisa só do Python 3.

```
python simulador.py
```

Os estados, o alfabeto e as transições ficam no começo do arquivo. Para testar outra linguagem, é só trocar esses valores.

Usei IA (Claude) como apoio no trabalho.
