![logo do projeto](assets/logo.png){ width="300" .center }
# Notas musicais

Notas musicais é um CLI para ajudar na formação de escalas e acordes e campos harmônicos

Toda aplicação é baseada em um comando chamado `notas-musicais`. Esse comando tem um subcomando relacionado
a cada ação que a aplicação pode realizar. Como `escalas`, `acordes` e `campo-harmonico` 

Temos dois comandos disponíveis `escala` e `acorde`

## Como usar?

## Escalas

Você pode chamar as escalas via linha de comando. Por exemplo:

```bash
poetry run notas-musicais
```

Retornando os graus e as notas correspondentes a essa escala

```bash
poetry run notas-musicais escala A maior

┏━━━┳━━━━┳━━━━━┳━━━━┳━━━┳━━━━┳━━━━━┓
┃ I ┃ II ┃ III ┃ IV ┃ V ┃ VI ┃ VII ┃
┡━━━╇━━━━╇━━━━━╇━━━━╇━━━╇━━━━╇━━━━━┩
│ A │ B  │ C#  │ D  │ E │ F# │ G#  │
└───┴────┴─────┴────┴───┴────┴─────┘
```


### Alteração na escala

O primeiro parãmetro do CLI é a tônica da escala que deseja exibir. Dessa forma você pode alterar a escala retornada. Por exemplo a escala de F#

```bash
poetry run notas-musicais escala F# maior

┏━━━━┳━━━━┳━━━━━┳━━━━┳━━━━┳━━━━┳━━━━━┓
┃ I  ┃ II ┃ III ┃ IV ┃ V  ┃ VI ┃ VII ┃
┡━━━━╇━━━━╇━━━━━╇━━━━╇━━━━╇━━━━╇━━━━━┩
│ F# │ G# │ A#  │ B  │ C# │ D# │ F   │
└────┴────┴─────┴────┴────┴────┴─────┘
```

## Alteração na tonalidade

Você pode alterar a tonalidade da escala também! Esse é o segundo parâmetro da linha de comando Por exemplo, a escala de D# maior

```bash
poetry run notas-musicais escala D# menor
┏━━━━┳━━━━┳━━━━━┳━━━━┳━━━━┳━━━━┳━━━━━┓
┃ I  ┃ II ┃ III ┃ IV ┃ V  ┃ VI ┃ VII ┃
┡━━━━╇━━━━╇━━━━━╇━━━━╇━━━━╇━━━━╇━━━━━┩
│ D# │ F  │ F#  │ G# │ A# │ B  │ C#  │
└────┴────┴─────┴────┴────┴────┴─────┘
```

## Para Mais informações sobre o CLI

## Acordes

Uso básico

```bash
poetry run notas-musicais anorde C

┏━━━┳━━━━━┳━━━┓
┃ I ┃ III ┃ V ┃
┡━━━╇━━━━━╇━━━┩
│ C │ E   │ G │
└───┴─────┴───┘
```

### Variações na cifra

```bash
poetry run notaas-musicais acorde C+

┏━━━┳━━━━━┳━━━━┓
┃ I ┃ III ┃ V+ ┃
┡━━━╇━━━━━╇━━━━┩
│ C │ E   │ G# │
└───┴─────┴────┘
```


Até o momento você pode usar acordes maiores, menores, diminuto e aumentados

## Campo harmônico

Você pode chamar os campos harmônicos via o subcomando `campo-harmonico`. Por exemplo

```bash
poetry run notas-musicais campo-harmonico

┏━━━┳━━━━┳━━━━━┳━━━━┳━━━┳━━━━┳━━━━━━┓
┃ I ┃ ii ┃ iii ┃ IV ┃ V ┃ vi ┃ vii° ┃
┡━━━╇━━━━╇━━━━━╇━━━━╇━━━╇━━━━╇━━━━━━┩
│ C │ Dm │ Em  │ F  │ G │ Am │ B°   │
└───┴────┴─────┴────┴───┴────┴──────┘
```

Por padrão os parâmetros utilizados são a tônica de `C` e o campo harmônico `maior`

### Alterações nos campos harmônicos

Vocẽ pode alterar os parametros da tônica ou da tonalidade

```bash
poetry run notas-musicais campo-harmonico [TONICA] [TONALIDADE] 
```

#### Alteração na tõnica do campo

Um exemplo com o campo harmônico de `E`

```bash
┏━━━┳━━━━━┳━━━━━┳━━━━┳━━━┳━━━━━┳━━━━━━┓
┃ I ┃ ii  ┃ iii ┃ IV ┃ V ┃ vi  ┃ vii° ┃
┡━━━╇━━━━━╇━━━━━╇━━━━╇━━━╇━━━━━╇━━━━━━┩
│ E │ F#m │ G#m │ A  │ B │ C#m │ D#°  │
└───┴─────┴─────┴────┴───┴─────┴──────┘
```

#### Alteração da tonalidade do capo

Um exemplo utilizando o campo harmônico de `E` na tonalidade `menor`:

```bash
┏━━━━┳━━━━━┳━━━━━┳━━━━┳━━━━┳━━━━┳━━━━━┓
┃ i  ┃ ii° ┃ III ┃ iv ┃ v  ┃ VI ┃ VII ┃
┡━━━━╇━━━━━╇━━━━━╇━━━━╇━━━━╇━━━━╇━━━━━┩
│ Em │ F#° │ G   │ Am │ Bm │ C  │ D   │
└────┴─────┴─────┴────┴────┴────┴─────┘
```


Você pode usar a flag `--help` para consultar mais opções

```bash
poetry run notas-musicais --help
                                                                                                                                                              
 Usage: notas-musicais [OPTIONS] COMMAND [ARGS]...                                                                                                            
                                                                                                                                                              
╭─ Options ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ --install-completion          Install completion for the current shell.                                                                                    │
│ --show-completion             Show completion for the current shell, to copy it or customize the installation.                                             │
│ --help                        Show this message and exit.                                                                                                  │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Commands ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ campo-harmonico                                                                                                                                            │
│ acorde                                                                                                                                                     │
│ escala                                                                                                                                                     │
╰───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
```
