![logo do projeto](assets/logo.png){ width="300" .center }
# Notas musicais

Notas musicais é um CLI para ajudar na formação de escalas e acordes

Temos dois comandos disponíveis `escala` e `acorde`

## Escalas

## Como usar?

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

## para Mais informações sobre o CLI

Você pode usar a flag `--help` para consultar mais opções

```bash
poetry run notas-musicais --help
                                                                                                                                                              
                                                                                                                                                              
 Usage: notas-musicais [OPTIONS] [TONICA] [TONALIDADE]                                                                                                               
                                                                                                                                                              
╭─ Arguments ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│   tonica          [TONICA]      Tônica da escala [default: C]                                                                                              │
│   tonalidade      [TONALIDADE]  Tonalidade da escala [default: maior]                                                                                      │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Options ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ --install-completion          Install completion for the current shell.                                                                                    │
│ --show-completion             Show completion for the current shell, to copy it or customize the installation.                                             │
│ --help                        Show this message and exit.                                                                                                  │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
```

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


Até o momente você pode usar acordes maiores, menores, diminuto e aumentados